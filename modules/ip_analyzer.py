
import ipaddress
import socket


def analyze_ip(address):
    address = address.strip()

    try:
        ip = ipaddress.ip_address(address)
    except ValueError:
        return {
            "valid": False,
            "error": "Endereço IP inválido."
        }

    return {
        "valid": True,
        "address": str(ip),
        "version": ip.version,
        "private": ip.is_private,
        "global": ip.is_global,
        "loopback": ip.is_loopback,
        "multicast": ip.is_multicast,
        "reserved": ip.is_reserved
    }


def resolve_hostname(hostname):
    try:
        results = socket.getaddrinfo(hostname, None)
        return sorted({item[4][0] for item in results})
    except socket.gaierror as error:
        raise RuntimeError(f"Falha na resolução: {error}") from error
