import time
import pytest
import json
from tests.common.sel_wait import Sel
from tests.common.login import pluses_login
from utils.screenshot import take_screenshot
@pytest.mark.pluses


def test_pluses_login(driver):
    sel = Sel(driver)
    log = driver.log

    locators = "Interval_Read_Performance_Trend"
    with open("configs/locators.json", "r", encoding="utf-8") as f:
        locators = json.load(f)[locators]
    #locators
    more_insights_xpath = locators["more_insights_xpath"]
    interval_trend_xpath = locators["interval_trend_xpath"]
    heading1_xpath = locators["heading1_xpath"]
    title1_xpath = locators["title1_xpath"]
    title1_status_xpath = locators["title1_status_xpath"]
    title1_descr_xpath = locators["title1_descr_xpath"]
    title2_xpath = locators["title2_xpath"]
    title2_status_xpath = locators["title2_status_xpath"]
    title2_descr_xpath = locators["title2_descr_xpath"]
    try:
        assert pluses_login(driver), "Login failed"
        sel.click(more_insights_xpath)
        heading_text = sel.find_element(heading1_xpath).text
        assert "Interval Read Performance" in heading_text   #, f"Expected 'Interval Read Performance' but got: '{heading_text}'"
        title1_text = sel.find_element(title1_xpath).text
        assert "Interval Read Performance Dashboard" in title1_text
        title1_status_text = sel.find_element(title1_status_xpath).text
        assert "Active" in title1_status_text
        title1_descr_text = sel.find_element(title1_descr_xpath).text
        assert "Interval Read Performance Dashboard (Near Real Time)" in title1_descr_text
        log.info(f"✅ Navigation successful. Heading: {heading_text} Title: {title1_text} Status: {title1_status_text} Description: {title1_descr_text}")
        take_screenshot(driver, "Interval Read Performance page loaded")
        sel.click(interval_trend_xpath)
        log.info("✅ Navigated to Interval Read Performance Trend successfully.")
    except (AssertionError, Exception) as e:
        driver.log.error(f"Test failed: {e}")
        raise
