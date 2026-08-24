from playwright.sync_api import sync_playwright

URL = "https://tradead.tixplus.jp/dragons/buy/bidding/listings/1930"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)

    page = browser.new_page(
        viewport={"width": 1280, "height": 2000},
        locale="ja-JP"
    )

    print("ページを開いています...")
    page.goto(URL, wait_until="domcontentloaded", timeout=60000)

    # JavaScriptによる表示を待つ
    page.wait_for_timeout(10000)

    print("ページタイトル:")
    print(page.title())

    print("\n--- ページ本文 ---")
    print(page.locator("body").inner_text())

    browser.close()
