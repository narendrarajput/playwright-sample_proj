from playwright.sync_api import *

from pages.base_page import BasePage


class UiActionRecorderPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page
        self.github_download = self.page.locator('a.action-btn.github')

    def is_github_download_option_present(self):
        return self.github_download.is_visible()

    def is_loaded(self):
        return self.locale["ui_action_recorder"]["title"] in self.page.title()
