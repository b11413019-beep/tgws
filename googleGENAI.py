import subprocess
import sys
import msvcrt

print("正在自動安裝 Google Gemini 套件...")
print("請稍候，安裝可能需要幾分鐘。\n")

try:
    subprocess.check_call([
        sys.executable, "-m", "pip",
        "install", "google-genai"
    ])

    print("\n安裝成功！")
    print("現在可以使用 Google Gemini API 了。")

except subprocess.CalledProcessError:
    print("\n安裝失敗，請檢查網路或 Python 設定。")

except Exception as e:
    print(f"\n發生錯誤：{e}")

print("\n按任意鍵結束...")
msvcrt.getch()