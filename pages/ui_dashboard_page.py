from playwright.sync_api import *

from pages.base_page import BasePage


class UiDashboardPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page
        self.logo = self.page.locator('.logo>h1')
        self.api_tab = self.page.locator(".nav").locator('nth:1')
        self.ui_action_record_btn = self.page.get_by_role('button', name='UI Action Recorder')

    def click_ui_action_recorder(self):
        with self.page.context.expect_page() as new_page_info:
            self.ui_action_record_btn.click()
            new_page = new_page_info.value
            new_page.wait_for_load_state()
            self.logger.info(f'navigated to new window. page title = {new_page.title()}')
            return new_page

    def is_loaded(self):
        return self.locale["dashboard"]["title"] in self.page.title()
