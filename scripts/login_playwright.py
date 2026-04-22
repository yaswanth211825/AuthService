from playwright.sync_api import sync_playwright
import pyotp
from app.core.config import settings

def run_upstox_login():
    with sync_playwright() as p:
        # Launching the browser (The Robot's Eyes)
        browser = p.chromium.launch(headless=True, args=["--no-sandbox", "--disable-dev-shm-usage"])
        page = browser.new_page()
        
        login_url = f"https://api.upstox.com/v2/login/authorization/dialog?client_id={settings.API_KEY}&redirect_uri={settings.REDIRECT_URI}&response_type=code"
        page.goto(login_url)

        # 1. Type Phone Number
        page.fill("input[name='mobile']", settings.MOBILE_NUMBER)
        page.click("button[type='submit']")

        # 2. Type TOTP
        otp = pyotp.TOTP(settings.TOTP_SECRET).now()
        page.fill("input[id='otp']", otp)
        page.click("button[type='submit']")

        # 3. Type 6-Digit PIN
        page.wait_for_selector("input[id='pin']")
        page.fill("input[id='pin']", settings.USER_PIN)
        page.click("button[type='submit']")

        # 4. Grab the "Magic Code" from the URL
        page.wait_for_url(f"*{settings.REDIRECT_URI}*")
        auth_code = page.url.split("code=")[1].split("&")[0]
        
        browser.close()
        return auth_code