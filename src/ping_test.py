
import subprocess
import re
import platform
import shutil


def ping_device(ip):
    system = platform.system()

    ping_path = shutil.which("ping")

    if ping_path is None:
        return {
            "ip": ip,
            "status": "Error",
            "average_latency": None,
            "packet_loss": 100.0,
            "sent": 4,
            "received": 0
        }

    if system == "Windows":
        command = [ping_path, "-n", "4", ip]
    else:
        command = [ping_path, "-c", "4", ip]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10
        )

        output = result.stdout + result.stderr

        match = re.search(r"(\d+(?:\.\d+)?)%\s*packet loss", output)

        if system == "Darwin":
            avg_match = re.search(r"=\s*[\d.]+/([\d.]+)/", output)
        elif system == "Windows":
            avg_match = re.search(r"Average = ([\d.]+)ms", output)
        else:
            avg_match = re.search(r"rtt min/avg/max.*?=\s*[\d.]+/([\d.]+)/", output)

        loss = float(match.group(1)) if match else 100.0
        average = float(avg_match.group(1)) if avg_match else None

        return {
            "ip": ip,
            "status": "Online" if result.returncode == 0 else "No response",
            "average_latency": average,
            "packet_loss": loss,
            "sent": 4,
            "received": round(4 * (100 - loss) / 100)
        }

    except (subprocess.TimeoutExpired, FileNotFoundError, OSError):
        return {
            "ip": ip,
            "status": "No response",
            "average_latency": None,
            "packet_loss": 100.0,
            "sent": 4,
            "received": 0
        }
