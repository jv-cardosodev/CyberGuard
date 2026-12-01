
import platform
import subprocess


def trace_route(target, max_hops=12):
    system = platform.system()

    if system == "Windows":
        command = [
            "tracert", "-d",
            "-h", str(max_hops),
            "-w", "800",
            target
        ]
    elif system == "Linux":
        command = [
            "traceroute", "-m", str(max_hops),
            "-w", "1", target
        ]
    else:
        raise RuntimeError("Sistema operacional não suportado.")

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=40,
            shell=False
        )

        return {
            "target": target,
            "output": result.stdout or result.stderr,
            "return_code": result.returncode
        }

    except subprocess.TimeoutExpired as error:
        raise RuntimeError("O traceroute excedeu o tempo limite.") from error
