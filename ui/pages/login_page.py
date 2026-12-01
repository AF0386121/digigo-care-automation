import json
import os
from dotenv import load_dotenv
load_dotenv()
from ui.pages.base_page import BasePage
from ui.locators.login_locators import LoginLocators
from config.config import Config

class LoginPage(BasePage):
    def _init_(self, page):
        super()._init_(page)
        self.base_url = Config.BASE_URL

    def open_app(self):
        self.goto(Config.BASE_URL)

    def enter_phone(self):
        with open("testdata/test_data.json") as f:
            data = json.load(f)
        phone = data["valid_patient"]["phone"]
        # Wait 90 sec for phone box to appear!
        self.page.locator("input[placeholder='Enter phone number']:visible").wait_for(timeout=90000)
        self.page.locator("input[placeholder='Enter phone number']:visible").click()
        self.page.locator("input[placeholder='Enter phone number']:visible").press_sequentially(phone, delay=100)

    def click_send_otp(self):
        self.page.get_by_role("button", name="GET OTP VIA WHATSAPP").click(timeout=20000)

    def select_profile(self):
        # Click VISIBLE card - Not hidden small text!
        self.page.locator("div:has-text('Test clinic'):visible").first.wait_for(timeout=30000)
        self.page.locator("div:has-text('Test clinic'):visible").first.click(timeout=30000)
        self.page.wait_for_timeout(2000)

    def enter_mpin(self):
        mpin = os.getenv("ADMIN_PIN")
        # MPIN box is NOT password type - Use VISIBLE input!
        self.page.locator("input:visible").first.wait_for(timeout=20000)
        self.page.locator("input:visible").first.click()
        self.page.locator("input:visible").first.press_sequentially(mpin, delay=100)
        self.page.get_by_role("button", name="CONTINUE").click(timeout=20000)

    def select_clinic(self):
        self.click(LoginLocators.CLINIC_CARD)

    def open_clinic(self):
        self.click(LoginLocators.CLINIC_CARD)
        self.click(LoginLocators.OPEN_BUTTON)

    def auto_login(self):
        self.open_app()
        self.enter_phone()          # Auto - Phone!
        self.click_send_otp()       # Auto - GET OTP!
        print("\nOTP sent! YOU type OTP!")
        self.page.wait_for_timeout(30000)  # YOU type OTP - 90 sec!
        print("\nNow YOU click Test clinic card!")
        self.page.wait_for_timeout(30000)  # YOU click Clinic - 30 sec!
        print("\nNow YOU type MPIN + Click CONTINUE!")
        self.page.wait_for_timeout(30000)  # YOU type MPIN - 30 sec!
        # Last page close in 1 sec!
        self.page.wait_for_timeout(1000)
        self.page.set_default_timeout(1000)