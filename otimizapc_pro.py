import customtkinter as ctk
import subprocess
import os
import threading
import ctypes
import sys
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def is_admin():
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def relaunch_as_admin():
    params = " ".join([f'"{arg}"' for arg in sys.argv])
    ctypes.windll.shell32.ShellExecuteW(
        None, "runas", sys.executable, params, None, 1
    )


class OtimizaPCPro(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("OtimizaPC PRO")
try:
    self.iconbitmap("icone_otimizapc.ico")
except Exception:
    pass
        self.geometry("1180x720")
        self.minsize(1000, 650)

        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.log_path = os.path.join(self.base_dir, "relatorio_otimizacao.txt")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_main_area()

        self.log("Aplicativo iniciado.")
        self.log(f"Modo administrador: {'SIM' if is_admin() else 'NÃO'}")
        self.update_status("Aguardando ação", "yellow")

    def _build_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=250, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsw")

        self.logo_label = ctk.CTkLabel(
            self.sidebar,
            text="OtimizaPC PRO",
            font=ctk.CTkFont(size=26, weight="bold")
        )
        self.logo_label.pack(pady=(24, 8), padx=20)

        self.subtitle_label = ctk.CTkLabel(
            self.sidebar,
            text="Manutenção, limpeza e\nreparo do Windows",
            justify="left"
        )
        self.subtitle_label.pack(pady=(0, 20), padx=20)

        self.btn_admin = ctk.CTkButton(
            self.sidebar,
            text="Abrir como administrador",
            command=self.open_as_admin
        )
        self.btn_admin.pack(fill="x", padx=18, pady=8)

        self.btn_report = ctk.CTkButton(
            self.sidebar,
            text="Abrir relatório",
            command=self.open_report
        )
        self.btn_report.pack(fill="x", padx=18, pady=8)

        self.btn_clear = ctk.CTkButton(
            self.sidebar,
            text="Limpar log da tela",
            command=self.clear_screen_log
        )
        self.btn_clear.pack(fill="x", padx=18, pady=8)

        self.theme_menu = ctk.CTkOptionMenu(
            self.sidebar,
            values=["dark", "light", "system"],
            command=self.change_theme
        )
        self.theme_menu.set("dark")
        self.theme_menu.pack(fill="x", padx=18, pady=(25, 8))

        self.admin_info = ctk.CTkLabel(
            self.sidebar,
            text="Admin: SIM" if is_admin() else "Admin: NÃO",
            text_color="lightgreen" if is_admin() else "orange"
        )
        self.admin_info.pack(pady=(12, 10), padx=18)

    def _build_main_area(self):
        self.main = ctk.CTkFrame(self, corner_radius=12)
        self.main.grid(row=0, column=1, sticky="nsew", padx=16, pady=16)
        self.main.grid_columnconfigure((0, 1), weight=1)
        self.main.grid_rowconfigure(3, weight=1)

        self.title_label = ctk.CTkLabel(
            self.main,
            text="Painel de Otimização do Windows",
            font=ctk.CTkFont(size=30, weight="bold")
        )
        self.title_label.grid(row=0, column=0, columnspan=2, sticky="w", padx=20, pady=(20, 8))

        self.status_label = ctk.CTkLabel(
            self.main,
            text="Status: aguardando ação",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="yellow"
        )
        self.status_label.grid(row=1, column=0, sticky="w", padx=20, pady=(0, 6))

        self.progress = ctk.CTkProgressBar(self.main)
        self.progress.grid(row=2, column=0, columnspan=2, sticky="ew", padx=20, pady=(0, 16))
        self.progress.set(0)

        self.card_rapido = ctk.CTkFrame(self.main, corner_radius=14)
        self.card_rapido.grid(row=3, column=0, sticky="nsew", padx=(20, 10), pady=(0, 12))
        self.card_rapido.grid_columnconfigure(0, weight=1)

        self.card_avancado = ctk.CTkFrame(self.main, corner_radius=14)
        self.card_avancado.grid(row=3, column=1, sticky="nsew", padx=(10, 20), pady=(0, 12))
        self.card_avancado.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            self.card_rapido,
            text="Ações rápidas",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(anchor="w", padx=16, pady=(16, 12))

        self.btn_dns = ctk.CTkButton(
            self.card_rapido,
            text="Limpar DNS",
            command=self.flush_dns
        )
        self.btn_dns.pack(fill="x", padx=16, pady=8)

        self.btn_temp = ctk.CTkButton(
            self.card_rapido,
            text="Abrir pasta TEMP",
            command=self.open_temp
        )
        self.btn_temp.pack(fill="x", padx=16, pady=8)

        self.btn_cleanmgr = ctk.CTkButton(
            self.card_rapido,
            text="Abrir limpeza de disco",
            command=self.open_cleanmgr
        )
        self.btn_cleanmgr.pack(fill="x", padx=16, pady=8)

        ctk.CTkLabel(
            self.card_avancado,
            text="Reparo avançado",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(anchor="w", padx=16, pady=(16, 12))

        self.btn_sfc = ctk.CTkButton(
            self.card_avancado,
            text="Executar SFC /SCANNOW",
            command=self.run_sfc
        )
        self.btn_sfc.pack(fill="x", padx=16, pady=8)

        self.btn_dism = ctk.CTkButton(
            self.card_avancado,
            text="Executar DISM /RestoreHealth",
            command=self.run_dism
        )
        self.btn_dism.pack(fill="x", padx=16, pady=8)

        self.btn_full = ctk.CTkButton(
            self.card_avancado,
            text="Reparo completo",
            command=self.run_full_repair
        )
        self.btn_full.pack(fill="x", padx=16, pady=8)

        self.log_box = ctk.CTkTextbox(self.main, corner_radius=12)
        self.log_box.grid(row=4, column=0, columnspan=2, sticky="nsew", padx=20, pady=(0, 20))

    def log(self, message):
        timestamp = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        line = f"[{timestamp}] {message}\n"
        self.log_box.insert("end", line)
        self.log_box.see("end")
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(line)

    def update_status(self, text, color="yellow"):
        self.status_label.configure(text=f"Status: {text}", text_color=color)

    def set_progress(self, value):
        self.progress.set(value)

    def run_command(self, command, requires_admin=False, start_msg=None, end_msg=None):
        def task():
            if requires_admin and not is_admin():
                self.update_status("requer administrador", "orange")
                self.log("Falha: este comando exige modo administrador.")
                return

            self.update_status("executando", "orange")
            self.set_progress(0.25)

            if start_msg:
                self.log(start_msg)
            self.log(f"Executando comando: {command}")

            try:
                process = subprocess.Popen(
                    command,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    shell=True,
                    text=True,
                    encoding="utf-8",
                    errors="ignore"
                )

                self.set_progress(0.5)

                if process.stdout:
                    for line in process.stdout:
                        clean = line.strip()
                        if clean:
                            self.log(clean)

                code = process.wait()
                self.set_progress(1.0)

                if code == 0:
                    self.update_status("concluído", "lightgreen")
                    self.log(end_msg or "Comando concluído com sucesso.")
                else:
                    self.update_status("concluído com aviso", "orange")
                    self.log(f"Comando finalizado com código {code}.")
            except Exception as e:
                self.update_status("erro", "red")
                self.log(f"Erro ao executar comando: {e}")

        threading.Thread(target=task, daemon=True).start()

    def flush_dns(self):
        self.run_command(
            "ipconfig /flushdns",
            requires_admin=False,
            start_msg="Iniciando limpeza de cache DNS.",
            end_msg="Limpeza de DNS concluída."
        )

    def open_temp(self):
        try:
            temp_path = os.path.expandvars(r"%TEMP%")
            os.startfile(temp_path)
            self.update_status("pasta TEMP aberta", "lightgreen")
            self.log(f"Pasta TEMP aberta: {temp_path}")
        except Exception as e:
            self.update_status("erro ao abrir TEMP", "red")
            self.log(f"Erro ao abrir TEMP: {e}")

    def open_cleanmgr(self):
        try:
            subprocess.Popen("cleanmgr", shell=True)
            self.update_status("limpeza de disco aberta", "lightgreen")
            self.log("A ferramenta Limpeza de Disco foi aberta.")
        except Exception as e:
            self.update_status("erro ao abrir limpeza", "red")
            self.log(f"Erro ao abrir cleanmgr: {e}")

    def run_sfc(self):
        self.run_command(
            "sfc /scannow",
            requires_admin=True,
            start_msg="Iniciando verificação SFC.",
            end_msg="SFC concluído."
        )

    def run_dism(self):
        self.run_command(
            "DISM /Online /Cleanup-Image /RestoreHealth",
            requires_admin=True,
            start_msg="Iniciando reparo DISM.",
            end_msg="DISM concluído."
        )

    def run_full_repair(self):
        def task():
            if not is_admin():
                self.update_status("requer administrador", "orange")
                self.log("Falha: o reparo completo exige modo administrador.")
                return

            self.update_status("reparo completo em andamento", "orange")
            self.set_progress(0.1)
            self.log("Iniciando reparo completo.")

            commands = [
                ("sfc /scannow", "Rodando SFC."),
                ("DISM /Online /Cleanup-Image /RestoreHealth", "Rodando DISM."),
                ("ipconfig /flushdns", "Limpando DNS."),
            ]

            total = len(commands)
            for i, (cmd, msg) in enumerate(commands, start=1):
                self.log(msg)
                try:
                    process = subprocess.Popen(
                        cmd,
                        stdout=subprocess.PIPE,
                        stderr=subprocess.STDOUT,
                        shell=True,
                        text=True,
                        encoding="utf-8",
                        errors="ignore"
                    )
                    if process.stdout:
                        for line in process.stdout:
                            clean = line.strip()
                            if clean:
                                self.log(clean)
                    process.wait()
                except Exception as e:
                    self.update_status("erro", "red")
                    self.log(f"Erro: {e}")
                    return

                self.set_progress(i / total)

            self.update_status("reparo completo concluído", "lightgreen")
            self.log("Reparo completo finalizado. Recomenda-se reiniciar o computador.")

        threading.Thread(target=task, daemon=True).start()

    def open_report(self):
        try:
            if os.path.exists(self.log_path):
                os.startfile(self.log_path)
                self.update_status("relatório aberto", "lightgreen")
                self.log("Relatório aberto.")
            else:
                self.update_status("relatório não encontrado", "orange")
                self.log("O relatório ainda não existe.")
        except Exception as e:
            self.update_status("erro ao abrir relatório", "red")
            self.log(f"Erro ao abrir relatório: {e}")

    def clear_screen_log(self):
        self.log_box.delete("1.0", "end")
        self.log("Tela de log limpa.")

    def open_as_admin(self):
        if is_admin():
            self.update_status("já está como administrador", "lightgreen")
            self.log("O aplicativo já está em modo administrador.")
            return
        try:
            self.log("Tentando reabrir como administrador.")
            relaunch_as_admin()
        except Exception as e:
            self.update_status("erro ao elevar privilégios", "red")
            self.log(f"Erro ao tentar abrir como administrador: {e}")

    def change_theme(self, new_theme):
        ctk.set_appearance_mode(new_theme)
        self.log(f"Tema alterado para: {new_theme}")


if __name__ == "__main__":
    app = OtimizaPCPro()
    app.mainloop()