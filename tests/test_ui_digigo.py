def test_ui_01_dashboard_opens(page, login_page):
    login_page.auto_login()
    assert "Dashboard" in page.content() or "Test Admin" in page.content()

def test_ui_02_patients_page(page, login_page, dashboard_page):
    login_page.auto_login()
    dashboard_page.click_patients()
    assert "Patients" in page.content()

def test_ui_03_add_appointment_button(page, login_page, dashboard_page):
    login_page.auto_login()
    dashboard_page.click_add_appointment()
    assert "Appointment" in page.content()