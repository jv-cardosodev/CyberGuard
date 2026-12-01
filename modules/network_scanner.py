
import platform
import socket
import subprocess


def get_network_info():
    hostname = socket.gethostname()
    local_ip = "Não identificado"

    connection = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        connection.connect(("8.8.8.8", 80))
        local_ip = connection.getsockname()[0]
    except OSError:
        pass
    finally:
        connection.close()

    if platform.system() == "Windows":
        command = ["ipconfig", "/all"]
    elif platform.system() == "Linux":
        command = ["ip", "addr"]
    else:
        command = None

    details = "Sistema não suportado para consulta automática."

    if command:
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                errors="replace",
                timeout=15,
                shell=False
            )
            details = result.stdout or result.stderr
        except (OSError, subprocess.TimeoutExpired) as error:
            details = f"Erro ao consultar adaptadores: {error}"

    return {
        "hostname": hostname,
        "local_ip": local_ip,
        "system": platform.system(),
        "version": platform.version(),
        "architecture": platform.machine(),
        "details": details
    }
