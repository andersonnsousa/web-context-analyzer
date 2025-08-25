from src.automation.login_engine import LoginEngine
from src.automation.browser_manager import BrowserManager
from src.core.config import Config
from src.core.logger import logger
import os
import json
from pathlib import Path

def perform_adaptive_login():
    analyses_dir = Config.ANALYSES_DIR
    if not analyses_dir.exists():
        logger.error("Nenhuma análise encontrada.")
        return

    all_paths = [p for p in analyses_dir.rglob("context.json")]
    if not all_paths:
        logger.error("Nenhum contexto encontrado.")
        return

    latest_analysis = max(all_paths, key=lambda x: x.stat().st_ctime)
    context_file = latest_analysis
    base_url = f"https://{context_file.parent.parent.name}"

    with open(context_file, "r", encoding="utf-8") as f:
        context = json.load(f)

    with BrowserManager() as driver:
        driver.get(base_url)
        engine = LoginEngine(driver)
        success = engine.adaptive_login(context)
        if success:
            input("\nLogin bem-sucedido! Pressione ENTER para fechar.")
        else:
            driver.save_screenshot("erro_login.png")
            input("\nFalha no login. Pressione ENTER para fechar.")

if __name__ == "__main__":
    perform_adaptive_login()