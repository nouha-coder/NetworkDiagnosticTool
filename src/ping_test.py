
import subprocess
import re
import platform


def ping_device(ip):
    system = platform.system()

    if system == "Windows":
        command = ["ping", "-n", "4", ip]
    else:
        command = ["ping", "-c", "4", ip]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10
        )

        output = result.stdout

        if system == "Darwin":
            match = re.search(r"(\d+(?:\.\d+)?)% packet loss", output)
            latency = re.search(r"round-trip min/avg/max", output)
            avg_match = re.search(r"=\s*[\d.]+/([\d.]+)/", output)
        else:
            match = re.search(r"(\d+)% packet loss", output)
            avg_match = re.search(r"Average = ([\d.]+)ms", output)

        loss = float(match.group(1)) if match else 100.0
        average = float(avg_match.group(1)) if avg_match else None

        return {
            "ip": ip,
            "status": "Online" if loss < 100 else "No response",
            "average_latency": average,
            "packet_loss": loss,
            "sent": 4,
            "received": round(4 * (100 - loss) / 100)
        }

    except subprocess.TimeoutExpired:
        return {
            "ip": ip,
            "status": "No response",
            "average_latency": None,
            "packet_loss": 100.0,
            "sent": 4,
            "received": 0
        }
