
from pathlib import Path
from datetime import datetime


REPORTS_DIR = Path("reports")


def export_report(entries, filename=None):
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    if not entries:
        raise ValueError("Não existem registros para exportar.")

    if filename is None:
        filename = datetime.now().strftime(
            "CyberGuard_%Y%m%d_%H%M%S.txt"
        )

    path = REPORTS_DIR / filename

    if path.suffix.lower() != ".txt":
        path = path.with_suffix(".txt")

    content = [
        "CYBERGUARD - RELATORIO DE SEGURANCA",
        "=" * 55,
        f"Gerado em: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}",
        ""
    ]

    content.extend(str(entry) for entry in entries)

    path.write_text("\n\n".join(content), encoding="utf-8")

    return path.resolve()
