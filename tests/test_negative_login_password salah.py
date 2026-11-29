import re

import pytest
from playwright.sync_api import Page, expect

@pytest.mark.smoke
@pytest.mark.login

def test_login_password_salah(warticket: Page):
    #Buka beranda
    warticket.get_by_role("link", name="Masuk").click()

    #Ngisi form login dengan email dan password yang salah
    warticket.get_by_test_id("inputLoginEmail").click()
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    warticket.get_by_test_id("inputLoginPassword").click()
    warticket.get_by_test_id("inputLoginPassword").fill("BudiSantosa")
    warticket.get_by_test_id("btnLoginSubmit").click()
    
    #validasi bahwa muncul error message "Email atau kata sandi salah."
    expect(warticket.get_by_test_id("txtLoginError")).to_contain_text("Email atau kata sandi salah.")
    expect(warticket.get_by_role('link', name='Masuk')).to_be_visible()