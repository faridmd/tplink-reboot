import time
import subprocess
import os

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# =========================
# CONFIG
# =========================
ROUTER_IP = "192.168.0.1"
PASSWORD = os.getenv("ROUTER_PASS", "xlhome2020")

LOGIN = True
REBOOT = True
HEADLESS = True   # debug = False biar keliatan

# =========================
# SETUP BROWSER
# =========================
def create_driver():
    options = Options()
    options.binary_location = "/usr/bin/chromium-browser"

    if HEADLESS:
        options.add_argument("--headless=new")

    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")

    service = Service("/usr/bin/chromedriver")
    driver = webdriver.Chrome(service=service, options=options)
    driver.set_window_size(1280, 800)

    return driver

# =========================
# HELPER FUNCTIONS
# =========================
def handle_controller_popup(driver):
    print("ð��� Cek popup controller...")

    try:
        btn = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.ID, "confirm-yes"))
        )

        driver.execute_script("arguments[0].click();", btn)
        print("â�� Klik Log in (ambil alih session)")

    except Exception as e:
        print("â�­ï¸� Tidak ada popup controller:", e)

def handle_reboot_confirm(driver):
    print("â� ï¸� Konfirmasi reboot...")
    btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[.//span[text()='Yes']]"))
    )
    driver.execute_script("arguments[0].click();", btn)
    print("ð��� Reboot dikonfirmasi")

def ping(host):
    result = subprocess.run(
        ["ping", "-c", "1", host],
        stdout=subprocess.DEVNULL
    )
    return result.returncode == 0

# =========================
# MAIN LOGIC
# =========================
driver = create_driver()

try:
    print("ð��� Buka router...")
    driver.get(f"http://{ROUTER_IP}")

    # =========================
    # LOGIN
    # =========================
    if LOGIN:
        print("ð��� Login...")
        password = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "pc-login-password"))
        )

        password.send_keys(PASSWORD)
        password.send_keys(Keys.ENTER)

        WebDriverWait(driver, 10).until(lambda d: "login" not in d.current_url)
        print("â�� Login sukses")

        # handle popup controller
        handle_controller_popup(driver)

        driver.save_screenshot("after_login.png")

    else:
        print("â�­ï¸� Skip login")

    # =========================
    # REBOOT
    # =========================
    if REBOOT:
        print("ð��� Klik reboot...")
        reboot_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, "topReboot"))
        )
        reboot_btn.click()

        handle_reboot_confirm(driver)

    else:
        print("â�­ï¸� Skip reboot")

    driver.save_screenshot("final_state.png")

except Exception as e:
    print("â�� Error:", e)
    driver.save_screenshot("error.png")

finally:
    driver.quit()

# =========================
# MONITOR REBOOT
# =========================
if REBOOT:
    print("â�³ Menunggu router mati...")
    while ping(ROUTER_IP):
        time.sleep(1)

    print("ð��¡ Menunggu router hidup kembali...")
    while not ping(ROUTER_IP):
        time.sleep(2)

    print("â�� Router sudah online lagi!")
