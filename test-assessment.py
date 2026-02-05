from utils.base_driver import get_driver
from utils.config import URL, EMAIL, PASSWORD
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.assessment_page import AssessmentPage

def test_create_assessment_with_valid_data():
    driver = get_driver()
    driver.get(URL)

    LoginPage(driver).login(EMAIL, PASSWORD)
    DashboardPage(driver).click_create_assessment()

    assessment = AssessmentPage(driver)
    assessment.create_assessment(
        title="Automation Bugathon Test",
        description="Assessment created during QA BugAThon automation testing"
    )

    assert "assessment" in driver.current_url.lower()
    driver.quit()
