from selenium.webdriver import Remote
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from src.core.config import Config
from src.core.logger import logger

class LoginEngine:
    def __init__(self, driver: Remote):
        self.driver = driver

    def adaptive_login(self, context: list) -> bool:
        logger.info("Iniciando login adaptativo...")
        email_field = self._find_email_field(context)
        password_field = self._find_password_field(context)
        submit_button = self._find_submit_button(context)

        if not password_field:
            logger.error("Campo de senha não encontrado.")
            return False

        try:
            if email_field:
                self._fill_field(email_field["xpath"], Config.EMAIL)
            self._fill_field(password_field["xpath"], Config.PASSWORD)
            if submit_button:
                self._click_button(submit_button["xpath"])
            else:
                self.driver.find_element(By.XPATH, password_field["xpath"]).send_keys("\n")
            logger.info("Login enviado.")
            return True
        except Exception as e:
            logger.error(f"Falha no login: {e}")
            return False

    def _find_email_field(self, context):
        keywords = ['email', 'usuario', 'user', 'login']
        for el in context:
            if el["tag"] == "input":
                full_text = f"{el['text']} {el['value']} {el['attributes'].get('placeholder', '')}".lower()
                if any(kw in full_text for kw in keywords):
                    return el
        return None

    def _find_password_field(self, context):
        for el in context:
            if el["tag"] == "input" and el["attributes"].get("type") == "password":
                return el
        return None

    def _find_submit_button(self, context):
        keywords = ['entrar', 'login', 'acessar']
        for el in context:
            if el["tag"] in ["input", "button"]:
                full_text = f"{el['text']} {el['value']}".lower()
                if any(kw in full_text for kw in keywords):
                    return el
        return None

    def _fill_field(self, xpath, value):
        field = WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.XPATH, xpath)))
        field.clear()
        field.send_keys(value)

    def _click_button(self, xpath):
        button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, xpath)))
        button.click()