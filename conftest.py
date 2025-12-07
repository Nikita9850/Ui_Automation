import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()

    # --- CI Friendly Settings ---
    options.add_argument("--headless=new")    # Run without opening browser
    options.add_argument("--disable-gpu")     # Fix CI browser rendering issues
    options.add_argument("--no-sandbox")      # Required for CI servers
    options.add_argument("--disable-dev-shm-usage")  # Prevent shared memory errors

    # --- Your Existing Settings ---
    options.add_argument("--start-maximized")
    options.add_argument("--disable-features=PasswordManagerLeakDetection")
    options.add_argument("--disable-features=ChromePasswordManagerUI")
    options.add_argument("--disable-features=PasswordManagerRedesign")
    options.add_argument("--disable-save-password-bubble")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-notifications")
    options.add_argument("--guest")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()
