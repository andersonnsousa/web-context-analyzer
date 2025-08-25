import argparse
import json
import os
import sys
from datetime import datetime
from urllib.parse import urlparse

from src.analyzer.scraper import WebScraper
from src.automation.browser_manager import BrowserManager
from src.automation.login_engine import LoginEngine
from src.core.config import Config
from src.core.logger import logger

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", type=str, required=True)
    parser.add_argument("--output-dir", type=str, required=True)
    args = parser.parse_args()

    with BrowserManager() as driver:
        scraper = WebScraper(driver)
        context = scraper.scrape(args.url)

        os.makedirs(args.output_dir, exist_ok=True)
        with open(os.path.join(args.output_dir, "context.json"), "w", encoding="utf-8") as f:
            json.dump(context, f, ensure_ascii=False, indent=2)

        if "login" in sys.argv:
            if Config.EMAIL and Config.PASSWORD:
                engine = LoginEngine(driver)
                engine.adaptive_login(context)
            else:
                logger.warning("Credenciais não definidas. Pulando login.")

if __name__ == "__main__":
    main()