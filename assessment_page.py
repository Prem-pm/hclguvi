from selenium.webdriver.common.by import By
import time

class AssessmentPage:
    def __init__(self, driver):
        self.driver = driver

    title = (By.ID, "assessmentTitle")
    description = (By.ID, "assessmentDescription")
    save_btn = (By.XPATH, "//button[contains(text(),'Save')]")

    def create_assessment(self, title, description):
        self.driver.find_element(*self.title).send_keys(title)
        self.driver.find_element(*self.description).send_keys(description)
        self.driver.find_element(*self.save_btn).click()
        time.sleep(2)
