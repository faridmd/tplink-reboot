# 🚀 TP-Link Auto Reboot (Selenium + Docker)

Script ini digunakan untuk **login ke web UI router TP-Link** dan melakukan **reboot otomatis** menggunakan Selenium (Chromium headless).

Cocok untuk:

* Router TP-Link (atau sejenis dengan UI serupa)
* Automation (cron / scheduler)
* Remote control via server (Armbian, VPS, dll)

---

## 🧠 Cara Kerja

1. Buka halaman router (`http://192.168.0.1`)
2. Input password
3. Handle popup (jika ada device lain login)
4. Masuk dashboard
5. Klik tombol reboot
6. Konfirmasi reboot

---

## 📦 Requirements

* Python 3.x
* Chromium
* Chromedriver
* Selenium

---

## 🐳 Menjalankan dengan Docker

### 1. Build Image

```bash
docker build -t tplink-reboot .
```

---

### 2. Run Container

```bash
docker run --rm tplink-reboot
```

Penjelasan:

* `--rm` → container otomatis dihapus setelah selesai
* Script akan langsung dijalankan

---

### 🔐 Custom Password (Opsional)

```bash
docker run --rm -e ROUTER_PASS=yourpassword tplink-reboot
```

---

## ⚙️ Konfigurasi Script

Di dalam `test.py`:

```python
ROUTER_URL = "http://192.168.0.1"
PASSWORD = os.getenv("ROUTER_PASS", "xlhome2020")

DO_LOGIN = True
DO_REBOOT = True
HEADLESS = True
```

### Penjelasan:

* `DO_LOGIN` → aktif/nonaktif login
* `DO_REBOOT` → aktif/nonaktif reboot
* `HEADLESS` → mode tanpa GUI

---

## ⏰ Menjalankan Otomatis (Cron)

Contoh: reboot setiap jam 3 pagi

```bash
crontab -e
```

Tambahkan:

```bash
0 3 * * * docker run --rm tplink-reboot
```

---

## ⚠️ Catatan Penting

* Pastikan IP router sesuai (`192.168.0.1`)
* Script dibuat berdasarkan UI TP-Link, bisa berbeda di model lain
* Script menggunakan Selenium → sensitif terhadap perubahan UI

---

## 🐛 Troubleshooting

### ❌ Chromedriver error

Pastikan versi:

```bash
chromium --version
chromedriver --version
```

Harus sama major version

---

### ❌ Element tidak ditemukan

* Tambahkan delay (`time.sleep`)
* Atau gunakan `WebDriverWait`

---

### ❌ Popup tidak ter-handle

Pastikan selector:

```html
id="confirm-yes"
```

---

## 💡 Tips

* Gunakan `HEADLESS = False` saat debugging
* Simpan screenshot untuk cek hasil:

```python
driver.save_screenshot("debug.png")
```

---

## 🔥 Use Case Lanjutan

* Auto reboot harian
* Integrasi dengan cron
* Monitoring jaringan
* Trigger dari API / webhook

---

## 📜 License

Free to use, modifikasi sesuka hati 😎
