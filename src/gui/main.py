import tkinter as tk
from tkinter import ttk, messagebox
import threading
import subprocess
import os
import sys
from urllib.parse import urlparse
from datetime import datetime
import json
from pathlib import Path

# Adiciona o diretório raiz ao sys.path
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.core.config import Config
from src.core.logger import logger

class WebAnalyzerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🌐 WebContext Analyzer")
        self.root.geometry("800x600")
        self.create_widgets()
        logger.info("GUI iniciada.")

    def create_widgets(self):
        ttk.Label(self.root, text="WebContext Analyzer", font=("Helvetica", 16, "bold")).pack(pady=10)
        ttk.Label(self.root, text="URL:").pack()
        self.url_var = tk.StringVar(value="https://")
        ttk.Entry(self.root, textvariable=self.url_var, width=50).pack(pady=5)
        ttk.Button(self.root, text="Analisar", command=self.start_analysis).pack(pady=10)
        ttk.Button(self.root, text="Login Rápido", command=self.quick_login).pack(pady=5)

        self.progress = ttk.Progressbar(self.root, length=400, mode="determinate")
        self.progress.pack(pady=10)
        self.progress_label = ttk.Label(self.root, text="Pronto.")
        self.progress_label.pack()

    def start_analysis(self):
        url = self.url_var.get().strip()
        if not url.startswith(("http://", "https://")):
            messagebox.showerror("Erro", "URL inválida.")
            return

        parsed = urlparse(url)
        domain = parsed.netloc.replace("www.", "")
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        output_dir = Config.ANALYSES_DIR / domain / timestamp
        output_dir.mkdir(parents=True, exist_ok=True)

        self.progress["value"] = 0
        self.progress_label.config(text="Iniciando...")

        thread = threading.Thread(target=self.run_analysis, args=(url, output_dir), daemon=True)
        thread.start()

    def run_analysis(self, url, output_dir):
        try:
            cmd = [sys.executable, "main.py", "--url", url, "--output-dir", str(output_dir)]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)

            if result.returncode != 0:
                raise Exception(result.stderr or "Erro desconhecido")

            self.progress["value"] = 100
            self.progress_label.config(text="✅ Concluído!")
            messagebox.showinfo("Sucesso", f"Análise salva em:\n{output_dir}")
        except Exception as e:
            self.progress_label.config(text="❌ Falha")
            messagebox.showerror("Erro", f"Falha:\n{str(e)}")

    def quick_login(self):
        def run():
            try:
                import autologin
                autologin.perform_adaptive_login()
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Erro", f"Falha no login:\n{e}"))
        thread = threading.Thread(target=run, daemon=True)
        thread.start()

if __name__ == "__main__":
    logger.info("="*60)
    logger.info("Iniciando WebContext Analyzer")
    logger.info(f"Diretório: {os.getcwd()}")
    try:
        root = tk.Tk()
        app = WebAnalyzerGUI(root)
        root.mainloop()
    except Exception as e:
        logger.critical(f"Falha crítica: {e}", exc_info=True)
        messagebox.showerror("Erro", f"Erro ao iniciar GUI:\n{e}")