import customtkinter as ctk
import subprocess
import os
import threading
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class OtimizaPC(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("OtimizaPC")
        self.geometry("1000x650")
        self.minsize(900, 600)

        self.log_path = os.path.join(os.path.dirname(__file__), "relatorio_otimizacao.txt")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsw")
        self.sidebar.grid_rowconfigure(8, weight=1)

        self.logo = ctk.CTkLabel(
            self.sidebar,
            text="OtimizaPC",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        self.logo.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.sublogo = ctk.CTkLabel(
            self.sidebar,
            text="Manutenção e reparo\ndo Windows",
            justify="left"
        )
        self.sublogo.grid(row=1, column=0, padx=20, pady=(0, 20))

        self.btn_dns = ctk.CTkButton(self.sidebar, text="Limpar DNS", command=self.limpar_dns)
        self.btn_dns.grid(row=2, column=0, padx=20, pady=8)

        self.btn_temp = ctk.CTkButton(self.sidebar, text="Abrir TEMP", command=self.abrir_temp)
        self.btn_temp.grid(row=3, column=0, padx=20, pady=8)

        self.btn_clean = ctk.CTkButton(self.sidebar, text="Limpeza de Disco", command=self.abrir_cleanmgr)
        self.btn_clean.grid(row=4, column=0, padx=20, pady=8)

        self.btn_sfc = ctk.CTkButton(self.sidebar, text="Rodar SFC", command=self.rodar_sfc)
        self.btn_sfc.grid(row=5, column=0, padx=20, pady=8)

        self.btn_dism = ctk.CTkButton(self.sidebar, text="Rodar DISM", command=self.rodar_dism)
        self.btn_dism.grid(row=6, column=0, padx=20, pady=8)

        self.btn_relatorio = ctk.CTkButton(self.sidebar, text="Abrir relatório", command=self.abrir_relatorio)
        self.btn_relatorio.grid(row=7, column=0, padx=20, pady=8)

        self.main = ctk.CTkFrame(self, corner_radius=12)
        self.main.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)
        self.main.grid_rowconfigure(2, weight=1)
        self.main.grid_columnconfigure(0, weight=1)

        self.title_label = ctk.CTkLabel(
            self.main,
            text="Painel de Otimização",
            font=ctk.CTkFont(size=26, weight="bold")
        )
        self.title_label.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")

        self.info_label = ctk.CTkLabel(
            self.main,
            text="Use os botões ao lado para executar tarefas de manutenção no Windows.",
            anchor="w",
            justify="left"
        )
        self.info_label.grid(row=1, column=0, padx=20, pady=(0, 10), sticky="w")

        self.log_box = ctk.CTkTextbox(self.main, corner_radius=10)
        self.log_box.grid(row=2, column=0, padx=20, pady=(10, 20), sticky="nsew")

        self.log("Aplicativo iniciado com interface profissional.")

    def log(self, mensagem):
        data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        linha = f"[{data}] {mensagem}\n"
        self.log_box.insert("end", linha)
        self.log_box.see("end")
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(linha)

    def executar_comando(self, comando):
        def tarefa():
            self.log(f"Executando: {comando}")
            try:
                resultado = subprocess.run(comando, shell=True, capture_output=True, text=True)
                if resultado.stdout:
                    self.log(resultado.stdout.strip())
                if resultado.stderr:
                    self.log(resultado.stderr.strip())
                self.log("Comando finalizado.")
            except Exception as e:
                self.log(f"Erro: {e}")

        threading.Thread(target=tarefa, daemon=True).start()

    def limpar_dns(self):
        self.executar_comando("ipconfig /flushdns")

    def abrir_temp(self):
        try:
            caminho = os.path.expandvars(r"%TEMP%")
            os.startfile(caminho)
            self.log(f"Pasta TEMP aberta: {caminho}")
        except Exception as e:
            self.log(f"Erro ao abrir TEMP: {e}")

    def abrir_cleanmgr(self):
        self.executar_comando("cleanmgr")

    def rodar_sfc(self):
        self.executar_comando("sfc /scannow")

    def rodar_dism(self):
        self.executar_comando("DISM /Online /Cleanup-Image /RestoreHealth")

    def abrir_relatorio(self):
        try:
            os.startfile(self.log_path)
            self.log("Relatório aberto.")
        except Exception as e:
            self.log(f"Erro ao abrir relatório: {e}")


if __name__ == "__main__":
    app = OtimizaPC()
    app.mainloop()