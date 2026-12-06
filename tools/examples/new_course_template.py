"""空白範本：任何類型的 Scratch 課程（躲避、迷宮、接東西、Flappy、問答…）都從這裡開始。

複製這個檔案，把「TODO」的地方換成新課程的內容，然後：
    python tools/examples/<新檔名>.py            # 產生作品＋寫出網頁到 lessons/<COURSE_ID>/
    python tools/check_site.py <COURSE_ID>       # 檢查
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from scratch_svg import svg, st, face, star_path, burst, text_svg
from sb3 import Blocks, Project
from audio import sfx, loop_song, save_wav
from lesson_site import Lesson, REPO

COURSE_ID = "my-new-game"            # TODO：英文小寫與連字號，例如 "maze-cat"
TITLE = "我的新遊戲"                   # TODO
OUT = os.path.join(REPO, "tools", "_out", COURSE_ID)
os.makedirs(OUT, exist_ok=True)

# ============ 1. 原創素材 ============
# TODO：畫角色。主角 260x220（中心 130,110），小物件 64x64（中心 32,32），背景 480x360。
HERO = [svg(f'<circle cx="130" cy="110" r="60" fill="#FFD23A"{st()}/>' + face(130, 105, 2, angry=False), 260, 220)] * 2
BACKDROP = svg('<rect width="480" height="360" fill="#BFE7FA"/>', 480, 360)
GAMEOVER = svg(text_svg("GAME OVER", 60, 240, 202, "#E8413A", 8), 480, 360)
music = open(save_wav(os.path.join(OUT, "music.wav"), loop_song(110, [(0, ""), (9, "m"), (5, ""), (7, "")] * 4, "marimba")), "rb").read()
ding = open(save_wav(os.path.join(OUT, "ding.wav"), sfx("ding")), "rb").read()

# ============ 2. 作品（起始專案、完成版） ============
VARS = {"var_score": ["分數", 0]}
SCORE, OVER = ("分數", "var_score"), ("遊戲結束", "bc_over")


def build(complete):
    H = Blocks("h")
    H.chain(H.hat_flag(30, 30), H.setvar(*SCORE, 0), H.goto_xy(0, 0), H.add("looks_show"))
    if complete:
        pass   # TODO：完成版的其他程式（移動、分身、碰撞、廣播…）
    proj = Project()
    proj.stage([("背景", BACKDROP)], [("音樂", music)], variables=VARS, broadcasts={"bc_over": "遊戲結束"})
    proj.sprite("主角", [("主角1", HERO[0], 130, 110), ("主角2", HERO[1], 130, 110)], [("叮", ding)], H.b, size=35)
    proj.show_variable("var_score", "分數", 5)
    return proj.save(os.path.join(OUT, ("完成版" if complete else "起始專案") + ".sb3"))


starter, complete = build(False), build(True)

# ============ 3. 教學網頁 ============
L = Lesson(COURSE_ID)
s0 = L.add_script("主角", "綠旗初始化", """當 @greenFlag 被點擊
變數 [分數 v] 設為 (0)
定位到 x:(0) y:(0)
顯示""")
stages = ["第一節｜TODO", "第二節｜TODO", "第三節｜TODO", "第四節｜TODO"]
L.step("1-1", 0, "打開起始專案", "檔案", ["下載下方的起始專案。", "選「檔案 → 從你的電腦挑選」打開。"],
       "角色和背景都在。這一步不拼積木。", kind="prepare", extra="starter")
L.step("1-2", 0, "綠旗：回到起點", "主角", ["點主角，拖出綠旗積木。", "接上分數設為 0、定位到 0,0、顯示。"],
       "按綠旗，主角回到中間，分數是 0。", script=s0,
       explanation={"points": ["每次開始都要歸零，分數才不會接著上一局。"]})
meta = {"unit": "節課", "fitBlocks": True, "duration": "4 節課，每節 40 分鐘", "audience": "國小四年級",
        "lead": "TODO：一句話說明怎麼一步步完成。", "note": "時間為估計，未完成可下節補作。",
        "sessionPlans": [{"title": t, "minutes": 40, "goal": "TODO", "timing": ["TODO 40 分"],
                          "carry": "沿用上一節作品。", "outcome": "TODO：這節結束時作品能做到什麼", "checkpoint": "TODO"}
                         for t in stages]}
course = {"version": 1, "title": TITLE, "summary": "TODO：一句話玩法",
          "audience": "國小四年級", "duration": "4 節課，每節 40 分鐘", "topics": ["TODO"],
          "cover": "assets/hero.svg", "materials": {},
          "player": {"width": 480, "height": 360, "fps": 30, "turbo": False, "compiler": False, "interpolation": False},
          "startLabel": "⚑ 綠旗開始", "readyMessage": "按綠旗開始。", "runningMessage": "遊戲進行中。",
          "stoppedMessage": "已停止。按綠旗再玩一次。", "sourceNote": "本課的角色、背景與音樂皆為本課程原創素材。",
          "keyboardInput": True, "targetIcons": {"主角": "hero.svg"}}
content = {"gameInfo": f"<span class=\"tag\">玩法筆記</span><h2>{TITLE}</h2><p>TODO</p><p><a href=\"tutorial.html\">跟著做 →</a></p>",
           "extras": '<template id="starter-content"><h3>下載專案檔</h3>'
                     '<p><a href="assets/starter.sb3" download>下載起始專案</a></p>'
                     '<p><a href="assets/complete.sb3" download>下載完成版（老師對照用）</a></p></template>'}
assets = {"hero.svg": HERO[0].encode(), "starter.sb3": starter, "complete.sb3": complete}

if __name__ == "__main__":
    if COURSE_ID == "my-new-game":
        print("這是範本：請先改 COURSE_ID 和內容再執行（避免把範本課程寫進網站）。")
    else:
        L.write(course, stages, meta, content, assets, complete)
        print("已寫出", L.dir)
