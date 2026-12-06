"""用無頭瀏覽器檢查網站：課程首頁、教學頁每一步（積木圖、圖片、圖解）、遊戲頁。

用法：python tools/check_site.py <課程id> [網站資料夾]    例：python tools/check_site.py xmas-shooter
需要：pip install playwright && playwright install chromium
截圖會存在 tools/_check/。
"""
import subprocess, sys, time, os
from playwright.sync_api import sync_playwright

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "tools", "_check")


def main(cid, port=8799, repo=REPO):
    os.makedirs(OUT, exist_ok=True)
    srv = subprocess.Popen([sys.executable, "-m", "http.server", str(port), "--directory", repo],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.5)
    base, problems = f"http://localhost:{port}", []
    try:
        with sync_playwright() as pw:
            b = pw.chromium.launch()
            page = b.new_page(viewport={"width": 1280, "height": 900})
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.goto(base + "/")
            import json
            n = len(json.load(open(os.path.join(repo, "courses.json")))["courses"])
            page.wait_for_function(f"document.querySelectorAll('.course-card').length >= {n}", timeout=20000)
            titles = page.locator(".course-card h2").all_inner_texts()
            print("課程首頁：", titles)
            if len(titles) != n:
                problems.append(("首頁", f"應有 {n} 門課，只顯示 {len(titles)} 門"))
            page.goto(f"{base}/lessons/{cid}/tutorial.html")
            page.wait_for_selector("#lesson h2", timeout=15000)
            total = int(page.locator("#counter").inner_text().split("/")[1])
            for i in range(total):
                page.wait_for_timeout(200)
                sid = page.locator("#lesson .eyebrow").inner_text().split("小步驟")[-1].strip()
                wrap = page.locator("#lesson .block-image")
                state = wrap.get_attribute("data-rendered") if wrap.count() else "-"
                bad = page.evaluate("()=>[...document.querySelectorAll('#lesson img')].filter(i=>!i.naturalWidth).map(i=>i.src)")
                if state == "error" or bad:
                    problems.append((sid, state, bad))
                if page.locator("#lesson .lesson-diagram").count():
                    page.locator("#lesson").screenshot(path=os.path.join(OUT, f"step_{sid}.png"))
                if i < total - 1:
                    page.click("#next")
            print(f"教學頁：{total} 步")
            page.goto(f"{base}/lessons/{cid}/game.html")
            page.wait_for_function("document.querySelector('#start') && !document.querySelector('#start').disabled", timeout=30000)
            page.click("#start")
            page.wait_for_timeout(3000)
            page.screenshot(path=os.path.join(OUT, "game.png"))
            print("遊戲頁：已載入並開始")
            b.close()
            print("JS 錯誤：", errors or "無")
            print("問題：", problems or "無")
            return not errors and not problems
    finally:
        srv.terminate()


if __name__ == "__main__":
    sys.exit(0 if main(sys.argv[1], repo=sys.argv[2] if len(sys.argv) > 2 else REPO) else 1)
