
import socket


def check_port(ip, port, timeout=2):
    try:
        with socket.create_connection((ip, port), timeout=timeout):
            return {
                "port": port,
                "status": "Open"
            }

    except ConnectionRefusedError:
        return {
            "port": port,
            "status": "Closed"
        }

    except (socket.timeout, OSError):
        return {
            "port": port,
            "status": "Not reachable"
        }


def scan_common_ports(ip):
    ports = [80, 443, 445, 3389]

    results = []

    for port in ports:
        result = check_port(ip, port)
        results.append(result)

    return results
