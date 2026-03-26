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

        self.title("OtimizaPC PRO")
        self.geometry("1100x650")

        self.log_path = os.path.join(os.path.dirname(__file__), "relatorio_otimizacao.txt")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ===== SIDEBAR =====
        self.sidebar = ctk.CTkFrame(self, width=240)
        self.sidebar.grid(row=0, column=0, sticky="ns")

        ctk.CTkLabel(
            self.sidebar,
            text="OtimizaPC",
            font=ctk.CTkFont(size=26, weight="bold")
        ).pack(pady=(20, 10))

        ctk.CTkLabel(
            self.sidebar,
            text="Sistema de otimização",
        ).pack(pady=(0, 20))

        self.btn_dns = ctk.CTkButton(self.sidebar, text="Limpar DNS", command=self.limpar_dns)
        self.btn_dns.pack(pady=8, padx=15, fill="x")

        self.btn_temp = ctk.CTkButton(self.sidebar, text="Abrir TEMP", command=self.abrir_temp)
        self.btn_temp.pack(pady=8, padx=15, fill="x")

        self.btn_sfc = ctk.CTkButton(self.sidebar, text="Reparar Sistema (SFC)", command=self.rodar_sfc)
        self.btn_sfc.pack(pady=8, padx=15, fill="x")

        self.btn_dism = ctk.CTkButton(self.sidebar, text="Reparo Profundo (DISM)", command=self.rodar_dism)
        self.btn_dism.pack(pady=8, padx=15, fill="x")

        # ===== AREA PRINCIPAL =====
        self.main = ctk.CTkFrame(self)
        self.main.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)
        self.main.grid_rowconfigure(3, weight=1)

        ctk.CTkLabel(
            self.main,
            text="Painel de Controle",
            font=ctk.CTkFont(size=28, weight="bold")
        ).grid(row=0, column=0, padx=20, pady=10, sticky="w")

        # ===== STATUS =====
        self.status_label = ctk.CTkLabel(self.main, text="Status: Aguardando", text_color="yellow")
        self.status_label.grid(row=1, column=0, padx=20, sticky="w")

        # ===== PROGRESSO =====
        self.progress = ctk.CTkProgressBar(self.main)
        self.progress.grid(row=2, column=0, padx=20, pady=10, sticky="ew")
        self.progress.set(0)

        # ===== LOG =====
        self.log_box = ctk.CTkTextbox(self.main)
        self.log_box.grid(row=3, column=0, padx=20, pady=10, sticky="nsew")

    # ===== LOG =====
    def log(self, msg):
        data = datetime.now().strftime("%H:%M:%S")
        texto = f"[{data}] {msg}\n"
        self.log_box.insert("end", texto)
        self.log_box.see("end")

        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(texto)

    # ===== EXECUÇÃO =====
    def executar(self, comando):
        def tarefa():
            self.status_label.configure(text="Status: Executando...", text_color="orange")
            self.progress.set(0.3)

            self.log(f"Executando: {comando}")

            try:
                subprocess.run(comando, shell=True)
                self.progress.set(1)
                self.status_label.configure(text="Status: Concluído", text_color="green")
                self.log("Finalizado com sucesso")

            except Exception as e:
                self.status_label.configure(text="Status: Erro", text_color="red")
                self.log(f"Erro: {e}")

        threading.Thread(target=tarefa).start()

    # ===== FUNÇÕES =====
    def limpar_dns(self):
        self.executar("ipconfig /flushdns")

    def abrir_temp(self):
        os.startfile(os.path.expandvars("%TEMP%"))
        self.log("Pasta TEMP aberta")

    def rodar_sfc(self):
        self.executar("sfc /scannow")

    def rodar_dism(self):
        self.executar("DISM /Online /Cleanup-Image /RestoreHealth")


if __name__ == "__main__":
    app = OtimizaPC()
    app.mainloop()