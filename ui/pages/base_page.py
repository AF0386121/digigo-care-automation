class BasePage:
    def __init__(self, page):
        self.page = page
        self.page.set_default_timeout(30000)

    def goto(self, url):
        self.page.goto(url,wait_until="domcontentloaded", timeout=90000)

    def click(self, locator):
        self.page.locator(locator).click()

    def fill(self, locator, value):
        self.page.locator(locator).fill(value)