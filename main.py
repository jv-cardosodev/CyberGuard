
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


    # ---------------- INTERFACE FUTURISTA ----------------

    def setup_style(self):
        self.root.configure(bg=BG)

    def build_interface(self):
        global BG, PANEL, CARD, ACCENT, TEXT, MUTED, GREEN, RED

        BG = "#050505"
        PANEL = "#0B0D10"
        CARD = "#101418"
        ACCENT = "#00E5FF"
        TEXT = "#F1F7FA"
        MUTED = "#82939B"
        GREEN = "#00E6A0"
        RED = "#FF5263"

        self.root.geometry("1280x800")
        self.root.minsize(1050, 680)
        self.root.configure(bg=BG)

        self.nav_buttons = {}
        self.pages = {}

        shell = tk.Frame(self.root, bg=BG)
        shell.pack(fill="both", expand=True)

        sidebar = tk.Frame(shell, bg="#080A0C", width=225)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        logo = tk.Frame(sidebar, bg="#080A0C")
        logo.pack(fill="x", padx=20, pady=(28, 35))

        tk.Label(
            logo, text="⬡", bg="#080A0C", fg=ACCENT,
            font=("Segoe UI", 30, "bold")
        ).pack(anchor="w")

        tk.Label(
            logo, text="CYBERGUARD", bg="#080A0C",
            fg=TEXT, font=("Segoe UI", 17, "bold")
        ).pack(anchor="w")

        tk.Label(
            logo, text="ADVANCED SECURITY SYSTEM",
            bg="#080A0C", fg=MUTED,
            font=("Segoe UI", 7, "bold")
        ).pack(anchor="w", pady=(3, 0))

        tk.Label(
            sidebar, text="MENU PRINCIPAL",
            bg="#080A0C", fg="#52636B",
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=20, pady=(0, 12))

        self.create_nav_button(sidebar, "◈  Visão geral", "dashboard")
        self.create_nav_button(sidebar, "⌘  Ferramentas", "tools")
        self.create_nav_button(sidebar, "▤  Relatórios", "reports")

        tk.Frame(sidebar, bg="#1A252B", height=1).pack(
            fill="x", padx=18, pady=22
        )

        tk.Label(
            sidebar, text="SISTEMA OPERACIONAL",
            bg="#080A0C", fg="#52636B",
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=20)

        tk.Label(
            sidebar, text="●  SISTEMA PRONTO",
            bg="#080A0C", fg=GREEN,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", padx=20, pady=12)

        tk.Label(
            sidebar, text=f"CYBERGUARD  |  v{VERSION}",
            bg="#080A0C", fg="#52636B",
            font=("Segoe UI", 8)
        ).pack(side="bottom", pady=20)

        main = tk.Frame(shell, bg=BG)
        main.pack(side="left", fill="both", expand=True)

        topbar = tk.Frame(
            main, bg="#090C0F", height=65,
            highlightbackground="#18252B", highlightthickness=1
        )
        topbar.pack(fill="x")
        topbar.pack_propagate(False)

        tk.Label(
            topbar, text="SECURITY OPERATIONS CENTER",
            bg="#090C0F", fg=MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(side="left", padx=25)

        self.status = tk.Label(
            topbar, text="● ONLINE",
            bg="#090C0F", fg=GREEN,
            font=("Segoe UI", 9, "bold")
        )
        self.status.pack(side="right", padx=25)

        self.page_container = tk.Frame(main, bg=BG)
        self.page_container.pack(fill="both", expand=True, padx=25, pady=22)

        self.dashboard = tk.Frame(self.page_container, bg=BG)
        self.tools = tk.Frame(self.page_container, bg=BG)
        self.reports = tk.Frame(self.page_container, bg=BG)

        self.pages = {
            "dashboard": self.dashboard,
            "tools": self.tools,
            "reports": self.reports
        }

        self.build_dashboard()
        self.build_tools()
        self.build_reports()

        self.show_page("dashboard")
        self.run_network_info()

    def create_nav_button(self, parent, label, page):
        button = tk.Button(
            parent, text=label, anchor="w",
            command=lambda: self.show_page(page),
            bg="#080A0C", fg=MUTED,
            activebackground="#10242A",
            activeforeground=ACCENT,
            relief="flat", bd=0,
            padx=18, pady=14,
            font=("Segoe UI", 10, "bold"),
            cursor="hand2"
        )
        button.pack(fill="x", padx=12, pady=3)
        self.nav_buttons[page] = button

    def show_page(self, page):
        for frame in self.pages.values():
            frame.pack_forget()

        self.pages[page].pack(fill="both", expand=True)

        for name, button in self.nav_buttons.items():
            if name == page:
                button.configure(bg="#10242A", fg=ACCENT)
            else:
                button.configure(bg="#080A0C", fg=MUTED)

    def section_title(self, parent, title, subtitle):
        tk.Label(
            parent, text=title,
            bg=BG, fg=TEXT,
            font=("Segoe UI", 23, "bold")
        ).pack(anchor="w")

        tk.Label(
            parent, text=subtitle,
            bg=BG, fg=MUTED,
            font=("Segoe UI", 9)
        ).pack(anchor="w", pady=(5, 20))

    def card(self, parent, title, value, color=ACCENT):
        frame = tk.Frame(
            parent, bg=CARD,
            highlightbackground="#1B3038",
            highlightthickness=1,
            padx=18, pady=18
        )

        tk.Label(
            frame, text=title.upper(),
            bg=CARD, fg=MUTED,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")

        number = tk.Label(
            frame, text=value,
            bg=CARD, fg=color,
            font=("Segoe UI", 18, "bold")
        )
        number.pack(anchor="w", pady=(12, 0))

        return frame, number

    def build_dashboard(self):
        self.section_title(
            self.dashboard,
            "Visão geral",
            "MONITORAMENTO E DIAGNÓSTICO DE REDE"
        )

        cards = tk.Frame(self.dashboard, bg=BG)
        cards.pack(fill="x", pady=(0, 20))
        cards.columnconfigure((0, 1, 2), weight=1)

        definitions = [
            ("IP LOCAL", "Consultando...", ACCENT),
            ("SISTEMA", platform.system(), "#A78BFA"),
            ("REGISTROS", "0", GREEN)
        ]

        self.ip_label = None
        self.os_label = None
        self.count_label = None

        for index, (title, value, color) in enumerate(definitions):
            frame, number = self.card(cards, title, value, color)
            frame.grid(row=0, column=index, sticky="nsew", padx=6)
            if index == 0:
                self.ip_label = number
            elif index == 1:
                self.os_label = number
            else:
                self.count_label = number

        action = tk.Frame(
            self.dashboard, bg=PANEL,
            highlightbackground="#1B3038",
            highlightthickness=1, padx=18, pady=15
        )
        action.pack(fill="x", pady=(0, 20))

        tk.Label(
            action, text="DIAGNÓSTICO DE REDE",
            bg=PANEL, fg=TEXT,
            font=("Segoe UI", 10, "bold")
        ).pack(side="left")

        tk.Button(
            action, text="ATUALIZAR REDE",
            command=self.run_network_info,
            bg="#00CFE8", fg="#001014",
            activebackground=ACCENT,
            relief="flat", padx=16, pady=9,
            font=("Segoe UI", 8, "bold"),
            cursor="hand2"
        ).pack(side="right")

        tk.Label(
            self.dashboard, text="LIVE ACTIVITY",
            bg=BG, fg=ACCENT,
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(0, 10))

        activity = tk.Frame(
            self.dashboard, bg=PANEL,
            highlightbackground="#1B3038",
            highlightthickness=1
        )
        activity.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(activity)
        scrollbar.pack(side="right", fill="y")

        self.dashboard_log = tk.Text(
            activity, bg=PANEL, fg="#B8CBD2",
            insertbackground=ACCENT,
            font=("Consolas", 9),
            relief="flat", padx=16, pady=14,
            wrap="word", state="disabled",
            yscrollcommand=scrollbar.set
        )
        self.dashboard_log.pack(fill="both", expand=True)
        scrollbar.configure(command=self.dashboard_log.yview)

    def build_tools(self):
        self.section_title(
            self.tools,
            "Ferramentas",
            "DIAGNÓSTICO TÉCNICO E ANÁLISE DE REDE"
        )

        form = tk.Frame(
            self.tools, bg=CARD,
            highlightbackground="#1B3038",
            highlightthickness=1, padx=18, pady=18
        )
        form.pack(fill="x", pady=(0, 18))

        tk.Label(
            form, text="ENDEREÇO IP OU DOMÍNIO",
            bg=CARD, fg=ACCENT,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")

        self.target = tk.Entry(
            form, bg="#050708", fg=TEXT,
            insertbackground=ACCENT,
            font=("Segoe UI", 11),
            relief="flat"
        )
        self.target.pack(fill="x", pady=10, ipady=10)

        tk.Label(
            form, text="PORTA TCP",
            bg=CARD, fg=MUTED,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")

        self.port = tk.Entry(
            form, bg="#050708", fg=TEXT,
            insertbackground=ACCENT,
            font=("Segoe UI", 10),
            relief="flat"
        )
        self.port.insert(0, "443")
        self.port.pack(fill="x", pady=(6, 14), ipady=8)

        buttons = tk.Frame(form, bg=CARD)
        buttons.pack(fill="x")

        actions = [
            ("REDE LOCAL", self.run_network_info),
            ("PING", self.run_ping),
            ("DNS", self.run_dns),
            ("TRACEROUTE", self.run_traceroute),
            ("PORTA TCP", self.run_port)
        ]

        for label, command in actions:
            tk.Button(
                buttons, text=label, command=command,
                bg="#10242A", fg=ACCENT,
                activebackground="#17404A",
                activeforeground=TEXT,
                relief="flat", padx=12, pady=10,
                font=("Segoe UI", 8, "bold"),
                cursor="hand2"
            ).pack(side="left", padx=(0, 7), pady=4)

        tk.Label(
            self.tools, text="RESULTADO DA OPERAÇÃO",
            bg=BG, fg=ACCENT,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", pady=(0, 8))

        output_frame = tk.Frame(
            self.tools, bg=PANEL,
            highlightbackground="#1B3038",
            highlightthickness=1
        )
        output_frame.pack(fill="both", expand=True)

        output_scroll = tk.Scrollbar(output_frame)
        output_scroll.pack(side="right", fill="y")

        self.output = tk.Text(
            output_frame, bg=PANEL, fg=TEXT,
            insertbackground=ACCENT,
            font=("Consolas", 9),
            relief="flat", padx=14, pady=14,
            wrap="word", state="disabled",
            yscrollcommand=output_scroll.set
        )
        self.output.pack(fill="both", expand=True)
        output_scroll.configure(command=self.output.yview)

    def build_reports(self):
        self.section_title(
            self.reports,
            "Relatórios",
            "HISTÓRICO DE ATIVIDADES DO CYBERGUARD"
        )

        panel = tk.Frame(
            self.reports, bg=PANEL,
            highlightbackground="#1B3038",
            highlightthickness=1
        )
        panel.pack(fill="both", expand=True, pady=(0, 15))

        scrollbar = tk.Scrollbar(panel)
        scrollbar.pack(side="right", fill="y")

        self.report_list = tk.Listbox(
            panel, bg=PANEL, fg=TEXT,
            selectbackground="#12404A",
            selectforeground=ACCENT,
            font=("Consolas", 9),
            relief="flat", bd=0,
            yscrollcommand=scrollbar.set
        )
        self.report_list.pack(fill="both", expand=True, padx=10, pady=10)
        scrollbar.configure(command=self.report_list.yview)

        tk.Button(
            self.reports, text="EXPORTAR RELATÓRIO TXT",
            command=self.export_report,
            bg="#00CFE8", fg="#001014",
            activebackground=ACCENT,
            relief="flat", padx=18, pady=12,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        ).pack(anchor="w")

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
