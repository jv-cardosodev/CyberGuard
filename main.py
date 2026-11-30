
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import socket
import subprocess
import platform
import threading
import queue
import datetime
import re
import ipaddress
from pathlib import Path

APP_NAME = "CyberGuard"
VERSION = "1.0.0"

BG = "#0B1120"
PANEL = "#111C30"
CARD = "#17243A"
ACCENT = "#16B8D4"
TEXT = "#E5EDF7"
MUTED = "#91A4BC"
GREEN = "#22C58B"
RED = "#F06464"


class CyberGuard:

    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("1120x740")
        self.root.minsize(900, 620)
        self.root.configure(bg=BG)

        self.events = queue.Queue()
        self.history = []
        self.busy = False

        self.setup_style()
        self.build_interface()

        self.write_log("CyberGuard iniciado.")
        self.write_log("Utilize somente redes e equipamentos autorizados.")

        self.root.after(100, self.process_events)
        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

    # ---------------- INTERFACE ----------------

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TNotebook",
            background=BG,
            borderwidth=0
        )
        style.configure(
            "TNotebook.Tab",
            background=PANEL,
            foreground=TEXT,
            padding=(18, 12),
            font=("Segoe UI", 10, "bold")
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", ACCENT)],
            foreground=[("selected", "#07111F")]
        )

    def build_interface(self):
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=25, pady=(20, 12))

        tk.Label(
            header,
            text=APP_NAME.upper(),
            font=("Segoe UI", 27, "bold"),
            fg=ACCENT,
            bg=BG
        ).pack(side="left")

        self.status = tk.Label(
            header,
            text="● ONLINE",
            font=("Segoe UI", 10, "bold"),
            fg=GREEN,
            bg=BG
        )
        self.status.pack(side="right", pady=12)

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=25, pady=8)

        self.dashboard = tk.Frame(notebook, bg=BG)
        self.tools = tk.Frame(notebook, bg=BG)
        self.reports = tk.Frame(notebook, bg=BG)

        notebook.add(self.dashboard, text="  DASHBOARD  ")
        notebook.add(self.tools, text="  FERRAMENTAS  ")
        notebook.add(self.reports, text="  RELATÓRIOS  ")

        self.build_dashboard()
        self.build_tools()
        self.build_reports()

        tk.Label(
            self.root,
            text=f"CYBERGUARD | VERSÃO {VERSION}",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 8)
        ).pack(pady=10)

    def card(self, parent, title, value, color=ACCENT):
        frame = tk.Frame(parent, bg=CARD, padx=18, pady=16)

        tk.Label(
            frame,
            text=title.upper(),
            bg=CARD,
            fg=MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")

        number = tk.Label(
            frame,
            text=value,
            bg=CARD,
            fg=color,
            font=("Segoe UI", 20, "bold")
        )
        number.pack(anchor="w", pady=(8, 0))

        return frame, number

    def build_dashboard(self):
        tk.Label(
            self.dashboard,
            text="Painel de controle",
            bg=BG,
            fg=TEXT,
            font=("Segoe UI", 20, "bold")
        ).pack(anchor="w", padx=20, pady=(20, 5))

        tk.Label(
            self.dashboard,
            text="Resumo do computador e das atividades de diagnóstico.",
            bg=BG,
            fg=MUTED
        ).pack(anchor="w", padx=20)

        cards = tk.Frame(self.dashboard, bg=BG)
        cards.pack(fill="x", padx=14, pady=22)

        c1, self.ip_label = self.card(cards, "IP local", "Consultando...")
        c2, self.os_label = self.card(
            cards, "Sistema operacional", platform.system()
        )
        c3, self.count_label = self.card(
            cards, "Registros", "0", GREEN
        )

        for item in (c1, c2, c3):
            item.pack(side="left", fill="both", expand=True, padx=6)

        tk.Button(
            self.dashboard,
            text="ATUALIZAR INFORMAÇÕES DE REDE",
            command=self.run_network_info,
            bg=ACCENT,
            fg="#07111F",
            relief="flat",
            padx=15,
            pady=10,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        ).pack(anchor="w", padx=20)

        tk.Label(
            self.dashboard,
            text="ATIVIDADE RECENTE",
            bg=BG,
            fg=ACCENT,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=20, pady=(18, 5))

        self.dashboard_log = tk.Text(
            self.dashboard,
            bg=PANEL,
            fg=TEXT,
            font=("Consolas", 9),
            relief="flat",
            padx=12,
            pady=12,
            wrap="word",
            state="disabled"
        )
        self.dashboard_log.pack(
            fill="both", expand=True, padx=20, pady=8
        )

        self.run_network_info()

    def build_tools(self):
        tk.Label(
            self.tools,
            text="Diagnóstico de rede",
            bg=BG,
            fg=TEXT,
            font=("Segoe UI", 20, "bold")
        ).pack(anchor="w", padx=20, pady=(20, 5))

        tk.Label(
            self.tools,
            text="Use somente destinos nos quais você tem autorização.",
            bg=BG,
            fg=MUTED
        ).pack(anchor="w", padx=20)

        form = tk.Frame(self.tools, bg=CARD, padx=18, pady=16)
        form.pack(fill="x", padx=20, pady=18)

        tk.Label(
            form,
            text="IP OU DOMÍNIO",
            bg=CARD,
            fg=ACCENT,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")

        self.target = tk.Entry(
            form,
            bg=BG,
            fg=TEXT,
            insertbackground=TEXT,
            font=("Segoe UI", 12),
            relief="flat"
        )
        self.target.pack(fill="x", pady=10, ipady=9)

        buttons = tk.Frame(form, bg=CARD)
        buttons.pack(fill="x")

        actions = [
            ("REDE LOCAL", self.run_network_info),
            ("PING", self.run_ping),
            ("DNS", self.run_dns),
            ("TRACEROUTE", self.run_traceroute),
            ("PORTA TCP", self.run_port)
        ]

        for name, command in actions:
            tk.Button(
                buttons,
                text=name,
                command=command,
                bg=ACCENT,
                fg="#07111F",
                activebackground="#5CD9EA",
                relief="flat",
                font=("Segoe UI", 8, "bold"),
                padx=11,
                pady=10,
                cursor="hand2"
            ).pack(side="left", padx=3, pady=5)

        tk.Label(
            form,
            text="PORTA TCP",
            bg=CARD,
            fg=MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", pady=(12, 5))

        self.port = tk.Entry(
            form,
            bg=BG,
            fg=TEXT,
            insertbackground=TEXT,
            font=("Segoe UI", 11),
            relief="flat"
        )
        self.port.insert(0, "443")
        self.port.pack(fill="x", ipady=7)

        tk.Label(
            self.tools,
            text="RESULTADO",
            bg=BG,
            fg=ACCENT,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", padx=20)

        self.output = tk.Text(
            self.tools,
            bg=PANEL,
            fg=TEXT,
            font=("Consolas", 10),
            relief="flat",
            padx=14,
            pady=14,
            wrap="word",
            state="disabled"
        )
        self.output.pack(
            fill="both", expand=True, padx=20, pady=8
        )

    def build_reports(self):
        tk.Label(
            self.reports,
            text="Relatórios",
            bg=BG,
            fg=TEXT,
            font=("Segoe UI", 20, "bold")
        ).pack(anchor="w", padx=20, pady=(20, 5))

        tk.Label(
            self.reports,
            text="Histórico de atividades do CyberGuard.",
            bg=BG,
            fg=MUTED
        ).pack(anchor="w", padx=20)

        self.report_list = tk.Listbox(
            self.reports,
            bg=PANEL,
            fg=TEXT,
            selectbackground=ACCENT,
            font=("Segoe UI", 9),
            relief="flat"
        )
        self.report_list.pack(
            fill="both", expand=True, padx=20, pady=15
        )

        tk.Button(
            self.reports,
            text="EXPORTAR RELATÓRIO TXT",
            command=self.export_report,
            bg=ACCENT,
            fg="#07111F",
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            padx=18,
            pady=12
        ).pack(anchor="w", padx=20, pady=(0, 20))

    # ---------------- EVENTOS E THREADS ----------------

    def process_events(self):
        try:
            while True:
                event = self.events.get_nowait()
                kind = event[0]

                if kind == "output":
                    self.append_output(event[1])

                elif kind == "log":
                    self.append_log(event[1])

                elif kind == "finish":
                    self.busy = False
                    self.status.configure(text="● ONLINE", fg=GREEN)

                elif kind == "ip":
                    self.ip_label.configure(text=event[1])

        except queue.Empty:
            pass

        if self.root.winfo_exists():
            self.root.after(100, self.process_events)

    def append_output(self, message):
        self.output.configure(state="normal")
        self.output.insert("end", message + "\n\n")
        self.output.see("end")
        self.output.configure(state="disabled")

    def append_log(self, entry):
        self.history.append(entry)

        self.dashboard_log.configure(state="normal")
        self.dashboard_log.insert("end", entry + "\n\n")
        self.dashboard_log.see("end")
        self.dashboard_log.configure(state="disabled")

        self.report_list.insert("end", entry)
        self.count_label.configure(text=str(len(self.history)))

    def write_log(self, message):
        timestamp = datetime.datetime.now().strftime(
            "%d/%m/%Y %H:%M:%S"
        )
        self.events.put(("log", f"[{timestamp}] {message}"))

    def execute(self, title, function):
        if self.busy:
            messagebox.showwarning(
                APP_NAME,
                "Aguarde a operação atual terminar."
            )
            return

        self.busy = True
        self.status.configure(text="● PROCESSANDO", fg=ACCENT)
        self.events.put(("output", f"--- {title} ---"))

        def worker():
            try:
                result = function()
                self.events.put(("output", result))
                self.write_log(f"{title}: concluído.")

            except Exception as error:
                self.events.put(("output", f"ERRO: {error}"))
                self.write_log(f"{title}: erro - {error}")

            finally:
                self.events.put(("finish",))

        threading.Thread(target=worker, daemon=True).start()

    # ---------------- VALIDAÇÃO ----------------

    def get_target(self):
        target = self.target.get().strip()

        if not target:
            raise ValueError("Informe um endereço IP ou domínio.")

        if len(target) > 253:
            raise ValueError("Endereço muito longo.")

        if target.startswith("-"):
            raise ValueError("Endereço inválido.")

        try:
            ipaddress.ip_address(target)
            return target
        except ValueError:
            pass

        if ":" in target:
            raise ValueError("Domínio ou endereço IPv6 inválido.")

        if not re.fullmatch(
            r"(?=.{1,253}$)(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)(?:\.(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?))*",
            target
        ):
            raise ValueError("Domínio inválido.")

        return target

    def validate_target(self):
        try:
            return self.get_target()
        except ValueError as error:
            messagebox.showerror("Dados inválidos", str(error))
            return None

    # ---------------- REDE LOCAL ----------------

    def network_info(self):
        hostname = socket.gethostname()

        try:
            connection = socket.socket(
                socket.AF_INET, socket.SOCK_DGRAM
            )
            connection.connect(("8.8.8.8", 80))
            local_ip = connection.getsockname()[0]
            connection.close()
        except OSError:
            local_ip = "Não identificado"

        command = (
            ["ipconfig", "/all"]
            if platform.system() == "Windows"
            else ["ip", "addr"]
        )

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
            details = f"Não foi possível consultar adaptadores: {error}"

        self.events.put(("ip", local_ip))

        return (
            "INFORMAÇÕES DO COMPUTADOR\n"
            + "=" * 45 + "\n"
            + f"Nome: {hostname}\n"
            + f"IP local: {local_ip}\n"
            + f"Sistema: {platform.system()}\n"
            + f"Versão: {platform.version()}\n"
            + f"Arquitetura: {platform.machine()}\n"
            + f"Python: {platform.python_version()}\n\n"
            + "ADAPTADORES DE REDE\n"
            + "=" * 45 + "\n"
            + details[:12000]
        )

    def run_network_info(self):
        self.execute("INFORMAÇÕES DE REDE", self.network_info)

    # ---------------- PING ----------------

    def run_ping(self):
        target = self.validate_target()
        if target is None:
            return

        self.execute("PING", lambda: self.ping(target))

    def ping(self, target):
        flag = "-n" if platform.system() == "Windows" else "-c"

        result = subprocess.run(
            ["ping", flag, "4", target],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=20,
            shell=False
        )

        return (
            f"Destino: {target}\n"
            f"Código de saída: {result.returncode}\n\n"
            f"{result.stdout or result.stderr}"
        )

    # ---------------- DNS ----------------

    def run_dns(self):
        target = self.validate_target()
        if target is None:
            return

        self.execute("CONSULTA DNS", lambda: self.dns_lookup(target))

    def dns_lookup(self, target):
        results = socket.getaddrinfo(target, None)

        addresses = sorted({
            item[4][0] for item in results
        })

        return (
            f"CONSULTA DNS\nDestino: {target}\n\n"
            + "\n".join(
                f"Endereço encontrado: {address}"
                for address in addresses
            )
        )

    # ---------------- TRACEROUTE ----------------

    def run_traceroute(self):
        target = self.validate_target()
        if target is None:
            return

        self.execute(
            "TRACEROUTE",
            lambda: self.traceroute(target)
        )

    def traceroute(self, target):
        if platform.system() == "Windows":
            command = [
                "tracert", "-d", "-h", "12", "-w", "800", target
            ]
        elif platform.system() == "Linux":
            command = [
                "traceroute", "-m", "12", "-w", "1", target
            ]
        else:
            raise RuntimeError(
                "Traceroute automático disponível para Windows e Linux."
            )

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            errors="replace",
            timeout=35,
            shell=False
        )

        return (
            f"ROTA DE REDE: {target}\n\n"
            f"{result.stdout or result.stderr}"
        )

    # ---------------- PORTA TCP ----------------

    def run_port(self):
        target = self.validate_target()
        if target is None:
            return

        try:
            port = int(self.port.get().strip())
            if not 1 <= port <= 65535:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Porta inválida",
                "Informe uma porta entre 1 e 65535."
            )
            return

        self.execute(
            "VERIFICAÇÃO TCP",
            lambda: self.check_port(target, port)
        )

    def check_port(self, target, port):
        addresses = socket.getaddrinfo(
            target,
            port,
            type=socket.SOCK_STREAM
        )

        errors = []

        for family, socktype, proto, _, address in addresses:
            connection = socket.socket(family, socktype, proto)
            connection.settimeout(3)

            try:
                connection.connect(address)

                return (
                    f"Destino: {target}\n"
                    f"Porta: {port}\n"
                    f"Protocolo: TCP\n"
                    f"Resultado: ABERTA / ACESSÍVEL\n"
                    f"IP: {address[0]}"
                )

            except OSError as error:
                errors.append(str(error))

            finally:
                connection.close()

        return (
            f"Destino: {target}\n"
            f"Porta: {port}\n"
            f"Protocolo: TCP\n"
            f"Resultado: FECHADA OU INACESSÍVEL\n"
            f"Detalhes: {'; '.join(errors)}"
        )

    # ---------------- EXPORTAÇÃO ----------------

    def export_report(self):
        if not self.history:
            messagebox.showinfo(
                APP_NAME,
                "Não existem registros para exportar."
            )
            return

        path = filedialog.asksaveasfilename(
            title="Salvar relatório CyberGuard",
            defaultextension=".txt",
            initialfile="CyberGuard_Relatorio.txt",
            filetypes=[("Arquivo de texto", "*.txt")]
        )

        if not path:
            return

        try:
            with open(path, "w", encoding="utf-8") as file:
                file.write("CYBERGUARD - RELATÓRIO\n")
                file.write("=" * 50 + "\n\n")
                file.write("\n\n".join(self.history))
                file.write(
                    f"\n\nVersão: {VERSION}\n"
                    f"Gerado em: {datetime.datetime.now()}\n"
                )

            messagebox.showinfo(
                APP_NAME,
                "Relatório exportado com sucesso."
            )

        except OSError as error:
            messagebox.showerror(
                "Erro ao exportar",
                str(error)
            )

    def close_app(self):
        if self.busy:
            if not messagebox.askyesno(
                APP_NAME,
                "Existe uma operação em andamento. Deseja fechar?"
            ):
                return

        self.root.destroy()


if __name__ == "__main__":
    window = tk.Tk()
    app = CyberGuard(window)
    window.mainloop()
