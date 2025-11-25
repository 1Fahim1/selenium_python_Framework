import os
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
import time

class Sel:
    def __init__(self, driver):
        self.driver = driver
        self.log = driver.log
        
    def get_text(self,path) -> str:
        try:
            element = WebDriverWait(self.driver, 25).until(
                EC.visibility_of_element_located((By.XPATH,path))
            )
            # WebDriverWait(self.driver, 30).until(lambda d: element.text is not None and element.text.strip() != "")
            self.log.info(f"Text from element: {element.text}")
            return element.text
        except Exception as e:
            self.log.error(f"Failed to get text from element: {path}. Error: {e}")
            raise
        
    def match_text(self, path, expected_text) -> bool:
        try:
            element = WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located((By.XPATH,path))
            )
            actual_text = element.text
            self.log.info(f"Matching text from element: expected '{expected_text}', actual '{actual_text}'")
            return actual_text == expected_text
        except Exception as e:
            self.log.error(f"Failed to match text from element: {path}. Error: {e}")
            raise
        
    def check_title(self) -> bool:
        return self.driver.title
    
    def double_click(self, path) -> None:
        try:
            element = WebDriverWait(self.driver, 25).until(
                EC.element_to_be_clickable((By.XPATH,path))
            )
            actions = ActionChains(self.driver)
            actions.double_click(element).perform()
            if element.text:
                self.log.info(f"double clicked on the {element.text}.")
            else:
                self.log.info(f"double clicked on the element.")
        except Exception as e:
            self.log.error(f"Failed to double-click on element: {path}. Error: {e}")
            raise
    
    def click(self, path) -> None:
        try:
            time.sleep(2)
            element = WebDriverWait(self.driver, 60).until(
                EC.element_to_be_clickable((By.XPATH, path))
            )
            if element.text:
                self.log.info(f"Clicked on the {element.text}.")
            else:
                self.log.info(f"Clicked on the element.")
            element.click()
        except Exception as e:
            self.log.error(f"[click] Failed to click on element: {path}. Error: {e}")
        
    def find_element(self, path):
        try:
            element = WebDriverWait(self.driver, 60).until(
                EC.presence_of_element_located((By.XPATH, path))
            )
            self.log.info(f"Found element: {path}")
            return element
        except:
            return False
        
    def scroll_to_bottom(self, path) -> None:
        try:
            element = WebDriverWait(self.driver, 60).until(
                EC.visibility_of_element_located((By.XPATH, path))
            )
            time.sleep(5)
            # Check if scrollable
            is_scrollable = self.driver.execute_script(
                "return arguments[0].scrollHeight > arguments[0].clientHeight;", element
            )
            if is_scrollable:
                self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", element)
                self.log.info(f"Scrolled to bottom of element")
            else:
                self.log.info(f"Element not scrollable: {path}")
        except Exception as e:
            self.log.error(f"Failed to scroll to bottom of element: {path}. Error: {e}")
            
    
    def input(self, path, input_text) -> None:
        try:
            element = WebDriverWait(self.driver, 60).until(
                EC.presence_of_element_located((By.XPATH, path))
            )
            element.clear()
            element.send_keys(input_text)
            self.log.info(f"Input text successful into element")
            return
        except Exception as e:
            self.log.error(f"Failed to fill input: {path}. Error: {e}")

    def file_insert(self, path, input_text) -> None:
        try:
            element = WebDriverWait(self.driver, 60).until(
                EC.presence_of_element_located((By.XPATH, path))
            )
            element.send_keys(input_text)
            self.log.info(f"Input text successful into element")
            return
        except Exception as e:
            self.log.warning("Check if the files are present at the location.")
            self.log.error(f"Failed to fill input: {path}. Error: {e}")
            
    def is_clickable(self, path) -> bool:
        try:
            element = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located((By.XPATH, path))
            )
            if element.get_attribute("aria-disabled"):
                self.log.info("Element is not clickable.")
                return False
            else:
                self.log.info("Element is clickable.")
                return True
        except Exception as e:
            self.log.error(f"failed to check if element is clickable: {path}. Error: {e}")
            return False
        
    def select_dropdown(self, dropdown_path, option_text) -> None:
        try:
            dropdown = WebDriverWait(self.driver, 60).until(
                EC.presence_of_element_located((By.XPATH, dropdown_path))
            )
            # dropdown.click()
            select = Select(dropdown)
            select.select_by_visible_text(option_text)
            self.log.info(f"Selected option '{option_text}' from dropdown.")
        except Exception as e:
            self.log.error(f"Failed to select option '{option_text}' from dropdown: {dropdown_path}. Error: {e}")
            raise
        
    def radio_button(self, path) -> None:
        try:
            element = WebDriverWait(self.driver, 60).until(
                EC.element_to_be_clickable((By.XPATH, path))
            )
            if not element.is_selected():
                element.click()
            self.log.info(f"Radio button selected.")
        except Exception as e:
            self.log.error(f"Failed to select radio button: {path}. Error: {e}")
            raise