from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time


def scrape_website(website):
    print("Launching local Chrome browser...")

    options = Options()
    options.add_argument("--headless")  # Comment out to see browser open
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--window-size=1920,1080")

    # Assumes chromedriver is in PATH
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        driver.get(website)
        time.sleep(5)  # Wait for JS to load; increase if needed
        html = driver.page_source
        print("Page loaded successfully.")
        return html
    finally:
        driver.quit()


def extract_body_content(html_content):
    soup = BeautifulSoup(html_content, "html.parser")
    body_content = soup.body
    if body_content:
        return str(body_content)
    return ""


def clean_body_content(body_content):
    soup = BeautifulSoup(body_content, "html.parser")

    for script_or_style in soup(["script", "style"]):
        script_or_style.decompose()

    cleaned_text = soup.get_text(separator="\n")
    cleaned_text = "\n".join(
        line.strip() for line in cleaned_text.splitlines() if line.strip()
    )

    return cleaned_text


def split_dom_content(dom_content, max_length=6000):
    return [
        dom_content[i : i + max_length]
        for i in range(0, len(dom_content), max_length)
    ]
