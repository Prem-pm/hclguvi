from utils.base_driver import get_driver
from utils.config import URL, EMAIL, PASSWORD
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_valid_login():
    driver = get_driver()
    driver.get(URL)

    login = LoginPage(driver)
    login.login(EMAIL, PASSWORD)

    dashboard = DashboardPage(driver)
    assert dashboard.is_dashboard_loaded() is True

    driver.quit()
