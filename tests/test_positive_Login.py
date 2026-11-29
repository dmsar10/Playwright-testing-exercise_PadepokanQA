import re

import pytest
from playwright.sync_api import Page, expect

@pytest.mark.smoke
@pytest.mark.login
def test_login_success(warticket: Page):
    #Buka beranda
    warticket.get_by_role("link", name="Masuk").click()
    
    #Ngisi form login dengan email dan password yang valid
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    warticket.get_by_test_id("inputLoginPassword").fill("Budi12345")
    warticket.get_by_role("button", name="Masuk").click()

    #Verifikasi bahwa login berhasil dengan memeriksa apakah nama pengguna muncul di halaman beranda
    expect(warticket.locator("#namaNavAkun")).to_contain_text("Budi")