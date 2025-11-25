import os
import pytest
import pathlib
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from utils.logger import get_logger
from dotenv import load_dotenv
import winsound 
@pytest.fixture
def driver(request):
    
    load_dotenv()

    """
    Initializes WebDriver, sets up folder structure:
    reports/<suite_name>_<timestamp>/<test_name>/screenshots/
    reports/<suite_name>_<timestamp>/<test_name>/logs/
    Also sets up per-test logger and attaches it to driver.
    """

    # Get test name and timestamp
    test_name = request.node.name
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # Get suite folder from pytest config (set in conftest.py)
    suite_folder = getattr(request.config, "suite_folder", None)
    if not suite_folder:
        # Fallback if suite_folder is not set
        project_root = pathlib.Path(__file__).resolve().parents[2]
        suite_folder = os.path.join(project_root, "reports", f"suite_{timestamp}")
        os.makedirs(suite_folder, exist_ok=True)

    # Create test case folder
    test_case_folder = os.path.join(suite_folder, test_name)
    screenshots_dir = os.path.join(test_case_folder, "screenshots")
    doc_dir = os.path.join(test_case_folder, "document")
    logs_dir = os.path.join(test_case_folder, "logs")

    os.makedirs(screenshots_dir, exist_ok=True)
    os.makedirs(logs_dir, exist_ok=True)
    os.makedirs(doc_dir, exist_ok=True)

    # Initialize logger for the test case
    log = get_logger(test_name, log_dir=logs_dir)
    log.info(f"\n--- Starting test: {test_name} at {timestamp} ---")
    log.info("Initializing the WebDriver")

    try:
        os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

        chrome_options = Options()
        # chrome_options.add_argument("--headless")  # Run in headless mode
        # chrome_options.add_argument("--window-size=1920,1080") # for headless mode
        # chrome_options.add_argument("--force-device-scale-factor=0.9")  # 80% zoom
        chrome_options.add_argument("--high-dpi-support=1")
        chrome_options.add_argument("--log-level=3")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])
        chrome_options.add_argument('--ignore-certificate-errors')
        chrome_options.add_argument('--allow-insecure-localhost')
        chrome_options.add_argument('--disable-web-security')
        chrome_options.add_argument('--disable-site-isolation-trials')
        chrome_options.add_argument('--start-maximized')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')

        # Block browser notification popups
        prefs = {
            "profile.default_content_setting_values.notifications": 2
        }
        chrome_options.add_experimental_option("prefs", prefs)

        service = Service()
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.maximize_window()
        log.info("WebDriver initialized and navigated to base URL")
    except Exception as e:
        log.error(f"Error initializing WebDriver: {e}")
        raise

    # Attach logger and screenshot dir to driver
    driver.log = log
    driver.screenshots_dir = screenshots_dir
    driver.test_module = test_name
    driver.doc_dir = doc_dir
    driver.count = 0
    yield driver

    try:
        log.info("Quitting the WebDriver")
        driver.quit()
        winsound.Beep(250, 1000)  # Beep sound to indicate test failure
        log.info("WebDriver quit successfully")
    except Exception as e:
        winsound.Beep(300, 500)  # Beep sound to indicate test completion
        log.error(f"Error quitting WebDriver: {e}")
        raise