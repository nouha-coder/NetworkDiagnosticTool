import platform
import socket
import subprocess
import re


def get_local_ip():
    try:
        connection = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        connection.connect(("192.0.2.1", 80))
        ip = connection.getsockname()[0]
        connection.close()
        return ip
    except OSError:
        return "Unavailable"


def get_default_gateway():
    system = platform.system()

    try:
        if system == "Darwin":
            result = subprocess.run(
                ["route", "-n", "get", "default"],
                capture_output=True,
                text=True,
                timeout=3
            )

            match = re.search(
                r"gateway:\s*(\S+)",
                result.stdout
            )

            return match.group(1) if match else "Unavailable"

        if system == "Linux":
            result = subprocess.run(
                ["ip", "route", "show", "default"],
                capture_output=True,
                text=True,
                timeout=3
            )

            match = re.search(
                r"default via (\S+)",
                result.stdout
            )

            return match.group(1) if match else "Unavailable"

        if system == "Windows":
            result = subprocess.run(
                ["ipconfig"],
                capture_output=True,
                text=True,
                timeout=3
            )

            for line in result.stdout.splitlines():
                if "Default Gateway" in line or "Passerelle par défaut" in line:
                    value = line.split(":")[-1].strip()

                    if value:
                        return value

    except (OSError, subprocess.TimeoutExpired):
        pass

    return "Unavailable"


def get_network_info():
    hostname = socket.gethostname()

    return {
        "hostname": hostname,
        "local_ip": get_local_ip(),
        "gateway": get_default_gateway(),
        "operating_system": platform.system(),
        "platform": platform.platform()
    }