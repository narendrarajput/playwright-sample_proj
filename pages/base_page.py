class BasePage:
    def __init__(self, page):
        self.page = page
        self.logger = getattr(page, "logger", None)
        self.locale = getattr(page, "locale", None)
        self.testdata = getattr(page, "testdata", None)

    def navigate(self, url):
        self.page.goto(url)

    def click(self, selector):
        self.page.click(selector)

    def type(self, selector, text):
        self.page.fill(selector, text)

    def wait_for_element(self, selector):
        self.page.wait_for_selector(selector)

    def get_page_title(self):
        return self.page.title()
