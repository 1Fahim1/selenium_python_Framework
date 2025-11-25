from docx import Document
from docx.shared import Inches
from pathlib import Path
from PIL import Image

def take_screenshot(driver, step_description):
    """
    Saves screenshot and appends it to a Word document with step description.
    The document is saved in the test folder alongside the screenshots.
    """
    # Use an attribute on driver to persist the counter per test case
    if not hasattr(driver, "_screenshot_counter"):
        driver._screenshot_counter = 1
    else:
        driver._screenshot_counter += 1

    filename = step_description.split(":")[0].strip().replace(" ", "_")
    if not hasattr(driver, "screenshots_dir"):
        raise AttributeError("driver is missing screenshots_dir attribute")
    if not hasattr(driver, "log"):
        raise AttributeError("driver is missing log attribute")

    # Define paths
    screenshots_dir = Path(driver.screenshots_dir)
    doc_dir = Path(driver.doc_dir)
    # Prepend the counter to the filename
    screenshot_path = screenshots_dir / f"{driver._screenshot_counter:02d}_{filename}.png"
    doc_path = doc_dir / "test_steps.docx"

    # Save screenshot
    driver.save_screenshot(str(screenshot_path))
    driver.log.info(f"Screenshot {filename} captured successfully")

    # Open or create Word document
    if doc_path.exists():
        doc = Document(doc_path)
    else:
        doc = Document()
        doc.add_heading(f"Test Steps for {driver.test_module}", 0)

    # Add step description and screenshot
    doc.add_heading(filename, level=1)
    doc.add_paragraph(step_description)
    try:
        with Image.open(screenshot_path) as img:
            img.verify()
        doc.add_picture(str(screenshot_path), width=Inches(6))
    except Exception as e:
        driver.log.error(f"Failed to add image to document: {e}")

    doc.add_paragraph("\n")
    doc.save(doc_path)
    # driver.log.info(f"Step added to document: {doc_path}")