import socket


def resolve_domain(domain):
    domain = domain.strip()

    if not domain:
        return {
            "domain": domain,
            "ip": None,
            "status": "Invalid domain"
        }

    try:
        ip = socket.gethostbyname(domain)

        return {
            "domain": domain,
            "ip": ip,
            "status": "Resolved"
        }

    except socket.gaierror:
        return {
            "domain": domain,
            "ip": None,
            "status": "Resolution failed"
        }


def reverse_dns_lookup(ip):
    try:
        hostname = socket.gethostbyaddr(ip)[0]

        return {
            "ip": ip,
            "hostname": hostname,
            "status": "Resolved"
        }

    except (socket.herror, socket.gaierror, OSError):
        return {
            "ip": ip,
            "hostname": None,
            "status": "No hostname found"
        }