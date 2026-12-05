
import json
import ipaddress
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "devices.json"


def load_devices():
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_devices(devices):
    with open(DATA_FILE, "w") as file:
        json.dump(devices, file, indent=4)


def add_device(name, ip):
    name = name.strip()
    ip = ip.strip()

    if not name:
        return False, "Enter a computer name."

    try:
        ipaddress.ip_address(ip)
    except ValueError:
        return False, "Invalid IP address."

    devices = load_devices()

    if any(device["ip"] == ip for device in devices):
        return False, "This IP address already exists."

    devices.append({
        "name": name,
        "ip": ip
    })

    save_devices(devices)
    return True, "Computer added successfully!"


def remove_device(ip):
    devices = load_devices()
    devices = [device for device in devices if device["ip"] != ip]
    save_devices(devices)
