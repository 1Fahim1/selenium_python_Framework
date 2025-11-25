import pytest
import pytest_html
import os
from datetime import datetime
from tests.common.base_test import driver  # makes 'driver' globally visible to pytest

# Create suite-level folder at the start of the test session
def pytest_sessionstart(session):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    suite_name = os.path.basename(session.config.rootdir)
    suite_folder = os.path.join("reports", f"{suite_name}_{timestamp}")
    os.makedirs(suite_folder, exist_ok=True)
    session.config.suite_folder = suite_folder

# Optional setup/teardown fixture
@pytest.fixture(autouse=True)
def setup_and_teardown():
    yield  # the test runs here

# Attach failure screenshot to HTML report
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver_instance = item.funcargs.get("driver", None)
        if driver_instance:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            screenshot_file = os.path.join(driver_instance.screenshots_dir, f"{item.name}_{timestamp}.png")
            os.makedirs(driver_instance.screenshots_dir, exist_ok=True)
            driver_instance.save_screenshot(screenshot_file)

            if hasattr(rep, "extra"):
                rep.extra.append(pytest_html.extras.png(screenshot_file))
            else:
                rep.extra = [pytest_html.extras.png(screenshot_file)]
