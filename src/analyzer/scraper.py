from selenium.webdriver import Remote
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from src.core.logger import logger
from src.core.utils import get_xpath

class WebScraper:
    def __init__(self, driver: Remote):
        self.driver = driver

    def scrape(self, url: str) -> list:
        logger.info(f"Analisando URL: {url}")
        self.driver.get(url)

        try:
            WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        except:
            logger.warning("Página carregou parcialmente.")

        self._scroll_to_bottom()

        elements = self.driver.find_elements(By.XPATH, """
            //*[
                (text() != '' and not(self::script or self::style))
                or @value
                or @type
                or @href
                or @onclick
                or @class
                or @id
            ]
        """)

        structure = []
        seen_xpaths = set()

        for el in elements:
            try:
                if not el.is_displayed():
                    continue

                attributes = {}
                for attr in ['name', 'id', 'class', 'type', 'placeholder', 'href', 'title', 'alt', 'value', 'src']:
                    val = el.get_attribute(attr)
                    if val:
                        attributes[attr] = val

                rect = el.rect
                tag = el.tag_name.lower()
                text = el.text.strip()
                value = el.get_attribute("value") or ""

                xpath = get_xpath(self.driver, el)
                if xpath in seen_xpaths:
                    continue
                seen_xpaths.add(xpath)

                item = {
                    "tag": tag,
                    "text": text,
                    "value": value,
                    "attributes": attributes,
                    "x": round(rect['x'], 2),
                    "y": round(rect['y'], 2),
                    "width": round(rect['width'], 2),
                    "height": round(rect['height'], 2),
                    "xpath": xpath
                }
                structure.append(item)
            except Exception as e:
                logger.warning(f"Ignorando elemento: {e}")

        structure.sort(key=lambda x: (x['y'], x['x']))
        logger.info(f"Extraídos {len(structure)} elementos.")
        return structure

    def _scroll_to_bottom(self, pause=1.5):
        last_height = self.driver.execute_script("return document.body.scrollHeight")
        while True:
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(pause)
            new_height = self.driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height