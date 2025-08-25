from selenium.webdriver.remote.webdriver import WebDriver
from selenium.common.exceptions import JavascriptException

def get_xpath(driver: WebDriver, element) -> str:
    try:
        return driver.execute_script("""
            function getXPath(elt) {
                if (elt.id) return '//*[@id="' + elt.id + '"]';
                if (elt === document.body) return 'body';
                let ix = 0;
                for (let s = elt.parentNode?.firstChild; s; s = s.nextSibling) {
                    if (s === elt) break;
                    if (s.nodeType === 1 && s.tagName === elt.tagName) ix++;
                }
                return getXPath(elt.parentNode) + '/' + elt.tagName + '[' + (ix+1) + ']';
            }
            return getXPath(arguments[0]);
        """, element)
    except JavascriptException:
        return "xpath:indisponível"