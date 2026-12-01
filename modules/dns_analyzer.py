
import socket


def lookup(domain):
    domain = domain.strip()

    if not domain or len(domain) > 253:
        raise ValueError("Informe um domínio válido.")

    try:
        results = socket.getaddrinfo(domain, None)
    except socket.gaierror as error:
        raise RuntimeError(f"Erro na consulta DNS: {error}") from error

    addresses = sorted({
        item[4][0] for item in results
    })

    if not addresses:
        raise RuntimeError("Nenhum endereço foi encontrado.")

    return {
        "domain": domain,
        "addresses": addresses
    }
