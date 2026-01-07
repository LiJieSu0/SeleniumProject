from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

from selenium.webdriver.chrome.options import Options
import os

# 使用 webdriver-manager 自動管理 Driver（推薦）
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

# 設定 Chrome Profile
options = Options()
# 使用專用的 Local Profile，避免跟原本的 Chrome 衝突
# 這樣第一次執行需要手動登入一次，之後就會記住
user_data_dir = os.path.join(os.getcwd(), 'chrome_profile')
options.add_argument(f"--user-data-dir={user_data_dir}")

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=options)

# 開啟 Google
driver.get("https://www.bing.com/images/create")

# 找到搜尋框並輸入文字
search_box = driver.find_element(By.ID, "gi_form_q")
search_box.send_keys("Python 自動化")
search_box.send_keys(Keys.RETURN)

# 等待 3 秒讓結果載入
time.sleep(3)

# 截圖
# driver.save_screenshot("google_search.png")

# 關閉瀏覽器
# driver.quit()  # 先註解掉，讓你即時看到狀況並手動登入