from playwright.sync_api import Page, expect
import pytest

@pytest.mark.smoke
@pytest.mark.E2E
def test_E2E_checkout(warticket: Page) -> None:
    #masuk ke link website
    warticket.goto("https://padepokanqa.com/warticket?ruang=p69en3jxdzh8#/")
    #masuk ke halaman login dan verifikasi halaman login
    warticket.get_by_test_id("btnHeaderLogin").click()
    expect(warticket.get_by_role("main")).to_contain_text("Masuk ke WarTicket")
    #Ngisi form login dengan email dan password yang valid
    warticket.get_by_test_id("inputLoginEmail").click()
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    warticket.get_by_test_id("inputLoginPassword").click()
    warticket.get_by_test_id("inputLoginPassword").fill("Budi12345")
    warticket.get_by_test_id("btnLoginSubmit").click()
    #verifikasi login berhasil dengan memeriksa apakah nama pengguna muncul di halaman beranda
    expect(warticket.locator("#namaNavAkun")).to_contain_text("Budi")
    #memilih konser
    warticket.get_by_test_id("konser-harmoni-nusantara").click()
    #validasi halaman detail bahwa konser yang dipilih adalah konser yang benar
    expect(warticket.get_by_test_id("txtDetailTitle")).to_contain_text("Konser Harmoni Nusantara 2026")
    #memilih kategori tiket
    warticket.get_by_test_id("kategori-cat1").click()
    #validasi bahwa kategori tiket yang dipilih adalah kategori yang benar
    expect(warticket.get_by_role("strong")).to_contain_text("CAT 1")
    #input jumlah tiket yang ingin dibeli
    warticket.get_by_test_id("inputCheckoutQuantity").click()
    warticket.get_by_test_id("inputCheckoutQuantity").fill("2")
    #validasi bahwa total harga tiket yang harus dibayar adalah benar
    expect(warticket.get_by_text("Rp5.000.000", exact=True).first).to_be_visible()
    #submit checkout
    warticket.get_by_test_id("btnCheckoutSubmit").click()
    #validasi bahwa checkout berhasil
    expect(warticket.get_by_test_id("txtCheckoutSuccess").get_by_role("link")).to_contain_text("Lihat Pesanan Saya →")
    #menuju ke halaman pesanan saya
    warticket.get_by_role("link", name="Lihat Pesanan Saya →").click()
    #validasi bahwa halaman pesanan saya terbuka dan menampilkan pesanan yang baru saja dibuat
    expect(warticket.get_by_test_id("btnOrderPay")).to_contain_text("Bayar")
    #melakukan pembayaran
    warticket.get_by_test_id("btnOrderPay").click()
    #validasi bahwa pembayaran berhasil
    expect(warticket.get_by_role("main")).to_contain_text("Konser Harmoni Nusantara 2026")
    expect(warticket.get_by_test_id("badgeOrderStatus").first).to_contain_text("Lunas")
