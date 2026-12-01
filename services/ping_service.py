
import platform
import subprocess


def ping_host(target, count=4):
    flag = "-n" if platform.system() == "Windows" else "-c"

    try:
        result = subprocess.run(
            ["ping", flag, str(count), target],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=25,
            shell=False
        )

        return {
            "target": target,
            "success": result.returncode == 0,
            "return_code": result.returncode,
            "output": result.stdout or result.stderr
        }

    except subprocess.TimeoutExpired as error:
        raise RuntimeError("O teste de ping excedeu o tempo limite.") from error
