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
    except:
        return False


def relaunch_as_admin():
    params = " ".join([f'"{arg}"' for arg in sys.argv])
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, params, None, 1)


class OtimizaPCPro(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("OtimizaPC PRO")
        self.geometry("1180x720")
        self.minsize(1000, 650)

        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        self.log_path = os.path.join(self.base_dir, "relatorio_otimizacao.txt")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_main()

        self.log("Aplicativo iniciado.")
        self.update_status("Aguardando", "yellow")

    def _build_sidebar(self):
        sidebar = ctk.CTkFrame(self, width=250)
        sidebar.grid(row=0, column=0, sticky="ns")

        ctk.CTkLabel(
            sidebar, text="OtimizaPC", font=ctk.CTkFont(size=26, weight="bold")
        ).pack(pady=20)

        ctk.CTkButton(sidebar, text="Abrir como Admin", command=self.open_admin).pack(
            fill="x", padx=15, pady=5
        )
        ctk.CTkButton(sidebar, text="Limpar DNS", command=self.flush_dns).pack(
            fill="x", padx=15, pady=5
        )
        ctk.CTkButton(sidebar, text="Abrir TEMP", command=self.open_temp).pack(
            fill="x", padx=15, pady=5
        )
        ctk.CTkButton(sidebar, text="SFC", command=self.run_sfc).pack(
            fill="x", padx=15, pady=5
        )
        ctk.CTkButton(sidebar, text="DISM", command=self.run_dism).pack(
            fill="x", padx=15, pady=5
        )

    def _build_main(self):
        main = ctk.CTkFrame(self)
        main.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
        main.grid_rowconfigure(2, weight=1)

        self.status = ctk.CTkLabel(main, text="Status: aguardando", text_color="yellow")
        self.status.grid(row=0, column=0, padx=10, pady=5, sticky="w")

        self.progress = ctk.CTkProgressBar(main)
        self.progress.grid(row=1, column=0, padx=10, pady=5, sticky="ew")
        self.progress.set(0)

        self.log_box = ctk.CTkTextbox(main)
        self.log_box.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")

    def log(self, msg):
        time = datetime.now().strftime("%H:%M:%S")
        text = f"[{time}] {msg}\n"
        self.log_box.insert("end", text)
        self.log_box.see("end")

    def update_status(self, text, color):
        self.status.configure(text=f"Status: {text}", text_color=color)

    def run_command(self, cmd):
        def task():
            self.update_status("Executando...", "orange")
            self.progress.set(0.3)

            try:
                subprocess.run(cmd, shell=True)
                self.progress.set(1)
                self.update_status("Concluído", "green")
                self.log(f"{cmd} executado com sucesso")
            except Exception as e:
                self.update_status("Erro", "red")
                self.log(str(e))

        threading.Thread(target=task).start()

    def flush_dns(self):
        self.run_command("ipconfig /flushdns")

    def open_temp(self):
        os.startfile(os.path.expandvars("%TEMP%"))
        self.log("TEMP aberto")

    def run_sfc(self):
        self.run_command("sfc /scannow")

    def run_dism(self):
        self.run_command("DISM /Online /Cleanup-Image /RestoreHealth")

    def open_admin(self):
        if not is_admin():
            relaunch_as_admin()


if __name__ == "__main__":
    app = OtimizaPCPro()
    app.mainloop()
