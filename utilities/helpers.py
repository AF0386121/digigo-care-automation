import json

def auto_login(page, login_page):
    login_page.open_app()
    login_page.enter_phone()
    login_page.click_send_otp()
    print("\nOTP sent! Type OTP!")
    page.wait_for_timeout(60000)  # You type OTP manually
    login_page.select_clinic()
    login_page.open_clinic()