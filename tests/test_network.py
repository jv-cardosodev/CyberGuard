import unittest
from modules.ip_analyzer import analyze_ip
from modules.dns_analyzer import lookup
from modules.port_scanner import check_tcp_port
from core.engine import CyberGuardEngine


class CyberGuardTests(unittest.TestCase):

    def test_ip_valido(self):
        result = analyze_ip("192.168.1.1")
        self.assertTrue(result["valid"])
        self.assertEqual(result["version"], 4)

    def test_ip_invalido(self):
        result = analyze_ip("999.999.999.999")
        self.assertFalse(result["valid"])

    def test_ipv6(self):
        result = analyze_ip("::1")
        self.assertTrue(result["valid"])
        self.assertEqual(result["version"], 6)

    def test_dns_local(self):
        result = lookup("localhost")
        self.assertTrue(len(result["addresses"]) > 0)

    def test_porta_invalida(self):
        with self.assertRaises(ValueError):
            check_tcp_port("localhost", 70000)

    def test_motor_principal(self):
        engine = CyberGuardEngine()
        result = engine.analyze_ip("127.0.0.1")
        self.assertTrue(result["valid"])


if __name__ == "__main__":
    unittest.main(verbosity=2)