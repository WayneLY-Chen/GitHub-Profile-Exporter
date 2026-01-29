import pandas as pd
from bs4 import BeautifulSoup
import requests
import sys
sys.stdout.reconfigure(encoding='utf-8')


def scrape_github_profile():
    url = "https://github.com/WayneLY-Chen"

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    print(f"🔍 正在爬取你的 GitHub 首頁: {url} ...")

    try:
        response = requests.get(url, headers=headers)

        if response.status_code == 200:
            soup = BeautifulSoup(response.text, "html.parser")

            name_tag = soup.find("span", class_="p-name")
            name = name_tag.text.strip() if name_tag else "找不到名稱"

            username_tag = soup.find("span", class_="p-nickname")
            username = username_tag.text.strip() if username_tag else "找不到帳號"

            bio_tag = soup.find("div", class_="p-note")
            bio = bio_tag.text.strip() if bio_tag else "沒有自我介紹"

            print(f"👤 發現使用者: {name} ({username})")
            print(f"📝 自我介紹: {bio}\n")

            pinned_items = soup.find_all(
                "div", class_="pinned-item-list-item-content")

            repo_data = []

            print(f"📦 找到 {len(pinned_items)} 個置頂/熱門專案：")

            for item in pinned_items:

                repo_name_tag = item.find("span", class_="repo")
                repo_name = repo_name_tag.text.strip() if repo_name_tag else "未命名"

                repo_desc_tag = item.find("p", class_="pinned-item-desc")
                repo_desc = repo_desc_tag.text.strip() if repo_desc_tag else "無描述"

                lang_tag = item.find("span", itemprop="programmingLanguage")
                lang = lang_tag.text.strip() if lang_tag else "未知"

                print(f"   - [{lang}] {repo_name}: {repo_desc[:30]}...")

                repo_data.append({
                    "專案名稱": repo_name,
                    "程式語言": lang,
                    "專案描述": repo_desc,
                    "擁有者": name,
                    "連結": f"https://github.com/{username}/{repo_name}"
                })

            if repo_data:
                df = pd.DataFrame(repo_data)
                filename = "my_github_repos.xlsx"
                df.to_excel(filename, index=False)
                print(f"\n💾 成功！資料已儲存為 '{filename}'")
            else:
                print("\n⚠️ 找不到置頂專案，可能頁面結構改變或沒有置頂項目。")

        else:
            print(f"❌ 請求失敗，狀態碼: {response.status_code}")

    except Exception as e:
        print(f"發生錯誤: {e}")


if __name__ == "__main__":
    scrape_github_profile()
