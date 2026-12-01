
import socket


def check_tcp_port(target, port, timeout=3):
    if not 1 <= int(port) <= 65535:
        raise ValueError("A porta deve estar entre 1 e 65535.")

    port = int(port)

    try:
        addresses = socket.getaddrinfo(
            target,
            port,
            type=socket.SOCK_STREAM
        )
    except socket.gaierror as error:
        raise RuntimeError(f"Não foi possível resolver o destino: {error}") from error

    errors = []

    for family, socktype, proto, _, address in addresses:
        connection = socket.socket(family, socktype, proto)
        connection.settimeout(timeout)

        try:
            connection.connect(address)

            return {
                "target": target,
                "port": port,
                "status": "ABERTA / ACESSÍVEL",
                "ip": address[0]
            }

        except OSError as error:
            errors.append(str(error))

        finally:
            connection.close()

    return {
        "target": target,
        "port": port,
        "status": "FECHADA OU INACESSÍVEL",
        "details": "; ".join(errors)
    }
