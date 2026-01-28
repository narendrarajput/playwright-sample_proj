from pages.ui_action_recorder_page import UiActionRecorderPage
from pages.ui_dashboard_page import UiDashboardPage

def test_login(page, config, testdata,logger):
    dashboard_page = UiDashboardPage(page)
    assert dashboard_page.is_loaded()
    user = testdata.get("login_testdata.valid_user")
    logger.info(
        f"username= {user['email']} pass= {'*' * len(user['password'])}"
    )


def test_window_switch(page, config):
    dashboard_page = UiDashboardPage(page)
    new_page  = dashboard_page.click_ui_action_recorder()
    ui_action_record_page = UiActionRecorderPage(new_page)
    assert dashboard_page.is_loaded()
    assert ui_action_record_page.is_github_download_option_present()