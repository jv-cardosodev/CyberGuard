
from modules.network_scanner import get_network_info
from modules.ip_analyzer import analyze_ip, resolve_hostname
from modules.dns_analyzer import lookup
from modules.port_scanner import check_tcp_port

from services.ping_service import ping_host
from services.traceroute_service import trace_route


class CyberGuardEngine:

    def network_info(self):
        return get_network_info()

    def analyze_ip(self, address):
        return analyze_ip(address)

    def resolve_hostname(self, hostname):
        return resolve_hostname(hostname)

    def dns_lookup(self, domain):
        return lookup(domain)

    def ping(self, target):
        return ping_host(target)

    def traceroute(self, target):
        return trace_route(target)

    def check_port(self, target, port):
        return check_tcp_port(target, port)
