import os
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from time import sleep
from threading import Thread
import requests, urllib3

class Shadow_handler:
    @staticmethod
    def insert(driver,js_path,value):
        driver.execute_script(f"""
            const input = {js_path};
            input.focus();
            input.value = '{value}';
            input.dispatchEvent(new Event('input', {{ bubbles: true }}));
            """)
    @staticmethod
    def click(driver,js_path):
        driver.execute_script(f"""
            const path = {js_path};
            path.click();
            """)
    # @staticmethod
    # def click(driver,js_path):
    #     driver.execute_script(f"{js_path}.click();")
    @staticmethod
    def get_text(driver,js_path):
        driver.execute_script(f"""
            const path = {js_path};
            path.textContent;
            """)
    @staticmethod
    def get_title(driver, js_path):
        script = f"""
            const path = {js_path};
            return path ? path.getAttribute('title') : null;
        """
        return driver.execute_script(script)
    