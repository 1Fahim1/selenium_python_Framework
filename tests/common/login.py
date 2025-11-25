import os
import time
from dotenv import load_dotenv
from utils.screenshot import take_screenshot
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from configs import url
from tests.common.sel_wait import Sel
from tests.common.Shadow_handler import Shadow_handler
 
load_dotenv()
@staticmethod
def pluses_login(driver):
    try:
        """
            Navigates to the plusES URL and performs login using page objects.
            adds username password and add assertion for check
        """
        log = driver.log
        sel = Sel(driver)
 
        # Replace with your actual credentials and target URL
        username = os.getenv("plusES_USERNAME")
        password = os.getenv("plusES_PASSWORD")
        pluses_url = url.PLUSES_BASE_URL
        if not all([username, password, pluses_url]):
            log.error("❌ Missing one or more environment variables.")
            raise EnvironmentError("Required environment variables are not set.")
        log.info(f"Navigating to plusES URL: {pluses_url}")
        driver.get(pluses_url)
        time.sleep(5)
        sel.input("//input[@name='fld_useremail']", username)
        sel.input("//input[@name='fld_password']", password)
        sel.click("//input[@name='fld_submitLogin']")
        time.sleep(5)
        if "Reporting & Analytics" in driver.title:
            log.info(f"✅ Login successful. Title: {driver.title}")
            take_screenshot(driver, "Login to plusES successful")
            return True
        else:
            log.error(f"❌ Login failed. Current title: {driver.title}")
            raise RuntimeError("Login failed: Unexpected page title")
    except Exception as e:
        log.error(f"❌ Error during plusES login: {e}")
        take_screenshot(driver, "error_pluses_login")
        return False