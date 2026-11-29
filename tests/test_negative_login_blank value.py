import re

import pytest
from playwright.sync_api import Page, expect

@pytest.mark.smoke
@pytest.mark.login

def test_login_password_salah(warticket: Page):
    #Buka beranda
    warticket.get_by_role("link", name="Masuk").click()
    
    #Blank form login dan submit
    warticket.get_by_test_id("btnLoginSubmit").click()
    
    #validasi bahwa muncul error message "Isi email dan kata sandi."
    expect(warticket.get_by_test_id("txtLoginError")).to_contain_text("Isi email dan kata sandi.")
    expect(warticket.get_by_role('link', name='Masuk')).to_be_visible()