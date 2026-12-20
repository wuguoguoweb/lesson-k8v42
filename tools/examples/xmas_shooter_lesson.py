"""範例：「聖誕小鳥射擊」課程網頁的全部內容（步驟、積木、課程安排、說明）。

執行：python tools/examples/xmas_shooter_lesson.py [網站資料夾]
  不給網站資料夾時，會寫回這個 repo 的 lessons/xmas-shooter/（並登記到 courses.json）。
做新課程時：複製這個檔案，改 COURSE_ID、積木 S、步驟 lessons、課程安排 meta、course、說明 content。
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from lesson_site import Lesson, REPO

COURSE_ID = "xmas-shooter"
SITE = sys.argv[1] if len(sys.argv) > 1 else REPO
ASSET_DIR = os.path.join(REPO, "lessons", COURSE_ID, "assets")      # 素材來源（已轉成編輯器安全的 SVG）
PROJECTS = os.path.join(REPO, "tools", "_out")                       # 先執行 xmas_shooter_projects.py 產生

# ---------- 積木程式（角色, 標籤, scratchblocks 繁中語法） ----------
S = [
    ("小鳥", "綠旗、初始化與左右移動", """當 @greenFlag 被點擊
變數 [分數 v] 設為 (0)
變數 [生命 v] 設為 (3)
定位到 x:(0) y:(-125)
面朝 (0) 度
顯示
重複無限次
如果 <[向右 v] 鍵被按下？> 那麼
x 改變 (7)
結束
如果 <[向左 v] 鍵被按下？> 那麼
x 改變 (-7)
結束
結束"""),
    ("小鳥", "拍翅膀", """當 @greenFlag 被點擊
重複無限次
造型換成下一個
等待 (0.12) 秒
結束"""),
    ("小鳥", "按空白鍵發射", """當 @greenFlag 被點擊
重複無限次
如果 <[空白 v] 鍵被按下？> 那麼
建立 [子彈 v] 的分身
等待 (0.25) 秒
結束
結束"""),
    ("小鳥", "遊戲結束", """當收到訊息 [遊戲結束 v]
停止 [這個物件的其它程式 v]"""),
    ("敵人", "本體隱藏、製造分身", """當 @greenFlag 被點擊
隱藏
等待 (2) 秒
重複無限次
建立 [自己 v] 的分身
等待 (隨機取數 (0.6) 到 (1.3)) 秒
結束"""),
    ("敵人", "分身掉落、被打中、撞到小鳥", """當分身產生
造型換成 (隨機取數 (1) 到 (2))
定位到 x:(隨機取數 (-200) 到 (200)) y:(185)
顯示
重複直到 <(y 座標) < (-170)>
y 改變 (-3)
如果 <碰到 [子彈 v]？> 那麼
變數 [分數 v] 改變 (1)
播放音效 [啵 v]
造型換成 [爆炸 v]
等待 (0.2) 秒
分身刪除
結束
如果 <碰到 [小鳥 v]？> 那麼
變數 [生命 v] 改變 (-1)
播放音效 [咚 v]
如果 <(生命 :: variables) < (1)> 那麼
廣播訊息 [遊戲結束 v]
結束
分身刪除
結束
結束
分身刪除"""),
    ("敵人", "遊戲結束", """當收到訊息 [遊戲結束 v]
停止 [這個物件的其它程式 v]
分身刪除"""),
    ("子彈", "本體隱藏", """當 @greenFlag 被點擊
隱藏
音量設為 (40)%"""),
    ("子彈", "分身往上飛", """當分身產生
定位到 [小鳥 v] 位置
顯示
播放音效 [咻 v]
重複直到 <(y 座標) > (175)>
y 改變 (10)
如果 <碰到 [敵人 v]？> 那麼
等待 (0.05) 秒
分身刪除
結束
結束
分身刪除"""),
    ("子彈", "遊戲結束", """當收到訊息 [遊戲結束 v]
分身刪除"""),
    ("舞台", "背景音樂（起始專案已寫好）", """當 @greenFlag 被點擊
音量設為 (40)%
重複無限次
播放音效 [雪夜叮噹 v] 直到結束
結束"""),
    ("舞台", "遊戲結束停音樂", """當收到訊息 [遊戲結束 v]
停止 [這個物件的其它程式 v]
停播所有音效"""),
    ("GAME OVER", "開始時隱藏", """當 @greenFlag 被點擊
隱藏
定位到 x:(0) y:(0)"""),
    ("GAME OVER", "收到遊戲結束就出現", """當收到訊息 [遊戲結束 v]
圖層移到 [最上 v] 層
顯示"""),
    ("道具", "本體隱藏、製造分身", """當 @greenFlag 被點擊
隱藏
等待 (4) 秒
重複無限次
建立 [自己 v] 的分身
等待 (隨機取數 (3) 到 (5)) 秒
結束"""),
    ("道具", "分身掉落、吃到加分", """當分身產生
造型換成 (隨機取數 (1) 到 (2))
定位到 x:(隨機取數 (-200) 到 (200)) y:(185)
顯示
重複直到 <(y 座標) < (-170)>
y 改變 (-2.5)
如果 <碰到 [小鳥 v]？> 那麼
播放音效 [叮 v]
如果 <(造型 [編號 v]) = (1)> 那麼
造型換成 [+5 v]
變數 [分數 v] 改變 (5)
否則
造型換成 [+3 v]
變數 [分數 v] 改變 (3)
結束
等待 (0.3) 秒
分身刪除
結束
結束
分身刪除"""),
    ("道具", "遊戲結束", """當收到訊息 [遊戲結束 v]
停止 [這個物件的其它程式 v]
分身刪除"""),
]

N = {"P_MOVE": 0, "P_FLAP": 1, "P_SHOOT": 2, "P_OVER": 3, "E_SPAWN": 4, "E_CLONE": 5, "E_OVER": 6, "B_INIT": 7, "B_CLONE": 8,
     "B_OVER": 9, "S_MUSIC": 10, "S_OVER": 11, "O_INIT": 12, "O_SHOW": 13, "I_SPAWN": 14, "I_CLONE": 15, "I_OVER": 16}
nlines = [len(c.split("\n")) for _, _, c in S]

# ---------- 圖解設定 ----------
DIAG_ASSETS = {"background": "xmas_day.svg", "bird": "robin_1.svg", "enemies": ["snowball.svg", "crow.svg"],
               "bullet": "bullet.svg", "burst": "burst.svg", "items": ["gift.svg", "candy.svg"],
               "plus": ["plus5.svg", "plus3.svg"], "over": "gameover_text.svg"}


def diag(scene, caption):
    return {"kind": "shooter", "scene": scene, **DIAG_ASSETS, "caption": caption}


def full(name):
    return list(range(nlines[N[name]]))


def step(i, stage, title, target, actions, check, **kw):
    d = {"id": i, "stage": stage, "title": title, "target": target, "actions": actions, "check": check}
    if "script" in kw:
        d["script"] = N[kw.pop("script")]
        d["lines"] = kw.pop("lines")
        d["requiresBlocks"] = True
        d["added"] = kw.pop("added")
    d.update(kw)
    return d


E_BASE = [0, 1, 2, 3, 4, 5, 21, 22]
E_HIT = list(range(6, 13))
E_BIRD = [13, 14, 15, 19, 20]
E_LIFE = [16, 17, 18]
B_BASE = [0, 1, 2, 3, 4, 5, 10, 11]
I_BASE = [0, 1, 2, 3, 4, 5, 18, 19]

lessons = [
    # ===== 第一節 =====
    step("1-1", 0, "打開起始專案", "檔案", [
        "下載下方的「起始專案」。",
        "在 Scratch 選「檔案 → 從你的電腦挑選」，打開剛下載的檔案。",
        "確認有小鳥、敵人、子彈、道具四個角色，舞台是聖誕白天。"],
        "四個角色都在，左上角看得到「分數」和「生命」。這一步不拼積木。", kind="prepare", extra="starter"),
    step("1-2", 0, "認識角色的造型", "敵人 → 道具", [
        "點「敵人」，到「造型」分頁：1 雪球怪、2 搗蛋烏鴉、3 爆炸。",
        "點「道具」，造型依序是：1 禮物、2 拐杖糖、3 +5、4 +3。",
        "點舞台，看看老師已經寫好的背景音樂程式。"],
        "知道每個造型的編號；按綠旗會聽到音樂。", script="S_MUSIC", lines=full("S_MUSIC"), added=[],
        material="characters",
        explanation={"points": ["造型的編號很重要：之後會用「隨機取數 1 到 2」選敵人和道具的樣子。",
                                "舞台的音樂程式已經寫好，這一課不用改。"]}),
    step("1-3", 0, "綠旗：小鳥回到起點", "小鳥", [
        "點「小鳥」，到「事件」拖出綠旗積木。",
        "到「變數」接上：分數設為 0、生命設為 3。",
        "到「動作」接上：定位到 x 0、y −125，再接「面朝 0 度」。",
        "到「外觀」接上「顯示」。"],
        "按綠旗，小鳥回到下方中間、頭朝上；分數 0、生命 3。",
        script="P_MOVE", lines=[0, 1, 2, 3, 4, 5], added=[0, 1, 2, 3, 4, 5],
        explanation={"points": ["每次按綠旗都要重新開始，所以分數和生命要先歸零、重設。",
                                "面朝 0 度就是朝上，小鳥要往上射擊。"]}),
    step("1-4", 0, "左右鍵移動", "小鳥", [
        "在「顯示」下面接「控制：重複無限次」。",
        "迴圈裡放兩個「如果…那麼」。",
        "第一個：向右鍵被按下 → x 改變 7。",
        "第二個：向左鍵被按下 → x 改變 −7。"],
        "按綠旗，按住 ← → 鍵，小鳥會左右移動。",
        script="P_MOVE", lines=full("P_MOVE"), added=list(range(6, 14)),
        back="回到第 1-3 步的「綠旗、初始化與左右移動」；保留原積木，在星號位置新增。",
        explanation={"points": ["重複無限次：遊戲進行時要一直檢查有沒有按方向鍵。",
                                "x 是左右，向右加、向左減。數字越大，小鳥跑越快。"]}),
    step("1-5", 0, "拍拍翅膀", "小鳥", [
        "在空白處再拖一個綠旗積木（第二段程式）。",
        "接上重複無限次；裡面放「造型換成下一個」和「等待 0.12 秒」。"],
        "按綠旗，小鳥一邊移動，一邊拍翅膀。",
        script="P_FLAP", lines=full("P_FLAP"), added=full("P_FLAP"),
        explanation={"points": ["拍翅和移動要同時進行，所以分成兩段程式。",
                                "如果不等待，造型換太快會看起來在閃。"]}),
    step("1-6", 0, "敵人本體：製造分身", "敵人", [
        "點「敵人」，拖出綠旗積木，接上「隱藏」和「等待 2 秒」。",
        "接上重複無限次。",
        "迴圈裡放「建立自己的分身」，再接「等待（隨機取數 0.6 到 1.3）秒」。"],
        "按綠旗，敵人本體不見了，畫面上也還看不到分身，這是正常的：分身會跟本體一樣是隱藏的。下一步讓分身顯示、往下掉。",
        script="E_SPAWN", lines=full("E_SPAWN"), added=full("E_SPAWN"),
        explanation={"points": ["本體像印章，自己藏起來，只負責一直蓋出分身。",
                                "隨機等待讓敵人出現的時間不固定，玩家猜不到。"]}),
    step("1-7", 0, "敵人分身往下掉", "敵人", [
        "拖出「控制：當分身產生」。",
        "接上「造型換成（隨機取數 1 到 2）」。",
        "接上定位到 x（隨機取數 −200 到 200）、y 185，再接「顯示」。",
        "接上「重複直到 y 座標 < −170」，裡面放 y 改變 −3。",
        "迴圈外面、最下面接「分身刪除」。"],
        "按綠旗，雪球怪和烏鴉會從上面不同位置掉下來，到底就消失。",
        script="E_CLONE", lines=E_BASE, added=E_BASE,
        diagram=diag("falling", "本體隱藏負責製造；分身從上方隨機位置出現、往下掉，到 y＜−170 就刪除。"),
        explanation={"points": ["y 變小就是往下走。", "掉到畫面最下面的分身要刪除，不然會越積越多，遊戲變慢。"]}),
    step("1-8", 0, "第一節測試與存檔", "檔案", [
        "按綠旗，用 ← → 移動小鳥，看敵人掉下來。",
        "選「檔案 → 下載到你的電腦」，存成「聖誕射擊-第一節.sb3」。"],
        "小鳥會移動、拍翅；敵人會掉下來。碰到敵人還不會怎樣。", kind="checkpoint"),
    # ===== 第二節 =====
    step("2-1", 1, "子彈本體先藏起來", "子彈", [
        "點「子彈」，拖出綠旗積木。",
        "接上「隱藏」，再接「音效：音量設為 40%」。"],
        "按綠旗，子彈本體不見了。",
        script="B_INIT", lines=full("B_INIT"), added=full("B_INIT"),
        explanation={"points": ["子彈本體跟敵人本體一樣，只負責被複製。", "子彈射得很頻繁，聲音小一點才不會太吵。"]}),
    step("2-2", 1, "按空白鍵發射", "小鳥", [
        "點「小鳥」，再拖一個綠旗積木（第三段程式）。",
        "接上重複無限次，裡面放「如果 空白鍵被按下 那麼」。",
        "如果裡面放「建立 子彈 的分身」和「等待 0.25 秒」。"],
        "按綠旗再按空白鍵，畫面上還看不到子彈，這是正常的：分身會跟本體一樣是隱藏的。下一步寫「當分身產生」讓它顯示、往上飛。",
        script="P_SHOOT", lines=full("P_SHOOT"), added=full("P_SHOOT"),
        explanation={"points": ["小鳥自己不會飛出去，而是叫「子彈」生出一個分身。",
                                "等待 0.25 秒：按住空白鍵時，每 0.25 秒射一顆。",
                                "分身會複製本體的樣子和狀態。本體是隱藏的，所以分身一開始也看不到，要在「當分身產生」裡加「顯示」。"]}),
    step("2-3", 1, "子彈往上飛", "子彈", [
        "點「子彈」，拖出「當分身產生」。",
        "接上「定位到 小鳥 位置」、「顯示」、「播放音效 咻」。",
        "接上「重複直到 y 座標 > 175」，裡面放 y 改變 10。",
        "迴圈外面、最下面接「分身刪除」。"],
        "按綠旗再按住空白鍵，星星會從小鳥身上一直往上飛。",
        script="B_CLONE", lines=B_BASE, added=B_BASE,
        explanation={"points": ["子彈要從小鳥身上出發，所以先定位到小鳥的位置。",
                                "y 改變 10 比敵人掉下來的 3 快很多。"]}),
    step("2-4", 1, "子彈打到敵人就消失", "子彈", [
        "在重複直到裡、y 改變 10 下面，放「如果 碰到 敵人 那麼」。",
        "裡面放「等待 0.05 秒」和「分身刪除」。"],
        "按綠旗射擊；子彈碰到敵人會消失（敵人下一步才會爆炸）。",
        script="B_CLONE", lines=full("B_CLONE"), added=[6, 7, 8, 9],
        back="回到第 2-3 步的「分身往上飛」；保留原積木，在星號位置新增。",
        explanation={"points": ["為什麼要先等 0.05 秒？如果子彈一碰到就消失，敵人可能還來不及偵測到子彈。",
                                "多等一下下，敵人就有時間發現「我被打中了」。"]}),
    step("2-5", 1, "敵人被打中：爆炸、加分", "敵人", [
        "點「敵人」，回到「當分身產生」那段。",
        "在重複直到裡、y 改變 −3 下面，放「如果 碰到 子彈 那麼」。",
        "裡面依序放：分數改變 1、播放音效 啵、造型換成 爆炸、等待 0.2 秒、分身刪除。"],
        "按綠旗射擊；打中的敵人會爆炸、發出聲音，分數加 1。",
        script="E_CLONE", lines=E_BASE[:6] + E_HIT + E_BASE[6:], added=E_HIT,
        back="回到第 1-7 步的「分身掉落、被打中、撞到小鳥」；保留原積木，在星號位置新增。",
        diagram=diag("hit", "子彈往上飛，碰到敵人；敵人換成爆炸造型、分數加 1，再刪除分身。"),
        explanation={"points": ["先換成爆炸造型停 0.2 秒，玩家才看得到爆炸。", "分數適用於所有角色，所以敵人也能幫忙加分。"]}),
    step("2-6", 1, "第二節測試與存檔", "檔案", [
        "按綠旗，左右移動並射擊，看分數有沒有增加。",
        "存成「聖誕射擊-第二節.sb3」。"],
        "能射擊、打中會爆炸加分。被敵人撞到還不會扣命。", kind="checkpoint"),
    # ===== 第三節 =====
    step("3-1", 2, "撞到小鳥：扣一條命", "敵人", [
        "回到敵人的分身程式，在「打中」的如果下面，再放「如果 碰到 小鳥 那麼」。",
        "裡面放：生命改變 −1、播放音效 咚、分身刪除。"],
        "按綠旗，故意被敵人撞到；生命會減 1，撞到的敵人消失。",
        script="E_CLONE", lines=[i for i in full("E_CLONE") if i not in E_LIFE], added=E_BIRD,
        back="回到第 2-5 步的「分身掉落、被打中、撞到小鳥」；保留原積木，在星號位置新增。",
        explanation={"points": ["撞到後要刪除分身，不然它會黏在小鳥身上一直扣命。",
                                "爆炸時不會多扣命：敵人在「打中」的如果裡等 0.2 秒，等完就刪除，不會走到這一段。"]}),
    step("3-2", 2, "生命用完：廣播遊戲結束", "敵人", [
        "在「生命改變 −1」和「播放音效 咚」下面，放「如果 生命 < 1 那麼」。",
        "裡面放「事件：廣播訊息」，建立新訊息「遊戲結束」。"],
        "按綠旗，被撞 3 次後會送出「遊戲結束」；接收的程式下一步才做，所以遊戲還會繼續。",
        script="E_CLONE", lines=full("E_CLONE"), added=E_LIFE,
        back="回到第 3-1 步的「分身掉落、被打中、撞到小鳥」；保留原積木，在星號位置新增。",
        diagram=diag("life", "被撞到時生命減 1；生命小於 1 就廣播「遊戲結束」，所有角色一起收工。"),
        explanation={"points": ["遊戲結束時很多角色都要做事，用廣播一次通知全部。"]}),
    step("3-3", 2, "敵人收到結束就停", "敵人", [
        "在敵人的空白處拖出「當收到訊息 遊戲結束」。",
        "接上「停止 這個物件的其它程式」，再接「分身刪除」。"],
        "被撞 3 次後，敵人不再出現，畫面上的敵人消失。",
        script="E_OVER", lines=full("E_OVER"), added=full("E_OVER"),
        explanation={"points": ["本體停止製造新敵人；分身收到後自己刪除。", "分身刪除對本體沒有作用，所以本體不會被刪掉。"]}),
    step("3-4", 2, "小鳥收到結束就停", "小鳥", [
        "點「小鳥」，拖出「當收到訊息 遊戲結束」。",
        "接上「停止 這個物件的其它程式」。"],
        "結束後，小鳥不能再移動和射擊。",
        script="P_OVER", lines=full("P_OVER"), added=full("P_OVER"),
        explanation={"points": ["為什麼不用「停止全部」？它會把 GAME OVER 畫面的程式也停掉，畫面就出不來了。"]}),
    step("3-5", 2, "子彈收到結束就消失", "子彈", [
        "點「子彈」，拖出「當收到訊息 遊戲結束」。",
        "接上「分身刪除」。"],
        "結束後，還在飛的星星全部消失。",
        script="B_OVER", lines=full("B_OVER"), added=full("B_OVER")),
    step("3-6", 2, "舞台收到結束就停音樂", "舞台", [
        "點右下角的舞台，拖出「當收到訊息 遊戲結束」。",
        "接上「停止 這個物件的其它程式」和「停播所有音效」。"],
        "結束時音樂停下來。",
        script="S_OVER", lines=full("S_OVER"), added=full("S_OVER")),
    step("3-7", 2, "自己畫 GAME OVER", "新角色", [
        "滑鼠移到角色區右下角，選「繪畫」，新增空白角色。",
        "用「T」文字工具打 GAME OVER，換喜歡的顏色和字型。",
        "用選取工具把字放大，拖到畫布正中間。",
        "把角色名稱改成「GAME OVER」。"],
        "有一個寫著 GAME OVER 的新角色。可以自由設計，下面是範例。", kind="prepare", material="gameover",
        extra="gameover"),
    step("3-8", 2, "GAME OVER：開始時隱藏", "GAME OVER", [
        "點 GAME OVER 角色，拖出綠旗積木。",
        "接上「隱藏」和「定位到 x 0、y 0」。"],
        "按綠旗，GAME OVER 不見了。",
        script="O_INIT", lines=full("O_INIT"), added=full("O_INIT")),
    step("3-9", 2, "GAME OVER：收到結束就出現", "GAME OVER", [
        "拖出「當收到訊息 遊戲結束」。",
        "接上「圖層移到 最上 層」和「顯示」。"],
        "被撞 3 次後，畫面中間出現 GAME OVER。",
        script="O_SHOW", lines=full("O_SHOW"), added=full("O_SHOW"),
        explanation={"points": ["移到最上層：一定要蓋在小鳥和敵人上面，才不會被擋住。"]}),
    step("3-10", 2, "第三節測試與存檔", "檔案", [
        "按綠旗，故意被撞 3 次，看所有角色有沒有停下來、GAME OVER 有沒有出現。",
        "存成「聖誕射擊-第三節.sb3」。"],
        "完整的遊戲結束流程完成了。", kind="checkpoint"),
    # ===== 第四節 =====
    step("4-1", 3, "從敵人複製三段程式", "敵人 → 道具", [
        "點「敵人」，把綠旗、當分身產生、當收到訊息 遊戲結束 三段程式，一段一段拖到右下角「道具」的縮圖上，縮圖晃一下再放開。",
        "點「道具」，確認三段程式都複製過來了；敵人原本的程式還在。",
        "想一想：道具和敵人哪裡一樣？哪裡不一樣？（出現頻率、掉落速度、會不會被子彈打、碰到小鳥做什麼）",
        "「當收到訊息 遊戲結束」那段不用改，可以直接用。"],
        "道具有三段程式。先不要按綠旗測試，下面三步改完再試。", kind="prepare",
        diagram=diag("copy", "把敵人的三段程式拖到道具縮圖上就能複製；再對照兩者，綠底照用、橘底要改。"),
        explanation={"points": ["寫法很像的角色，可以複製程式再修改，比從頭拼快，也比較不會漏。",
                                "拖到角色縮圖上就是「複製」，原本角色的程式不會不見。",
                                "複製前後都要看清楚左下角選的是哪個角色，才不會改錯。"]}),
    step("4-2", 3, "改綠旗：出現得少一點", "道具", [
        "在道具的綠旗程式裡，把「等待 2 秒」改成 4 秒。",
        "把隨機等待的「0.6 到 1.3」改成「3 到 5」。"],
        "按綠旗，道具本體不見了，畫面上也還看不到分身，這是正常的；下一步改分身。",
        script="I_SPAWN", lines=full("I_SPAWN"), added=[2, 5],
        back="★ 是要修改數字的地方，其他積木照用。",
        explanation={"points": ["道具太多就沒有挑戰性，所以等比較久、出現得比較少。"]}),
    step("4-3", 3, "改分身：慢慢掉，不會被打", "道具", [
        "在「當分身產生」裡，把「y 改變 −3」改成 −2.5。",
        "把「如果 碰到 子彈 那麼」整段拖出來刪掉（包含裡面的積木）。",
        "先保留「如果 碰到 小鳥 那麼」的外框，下一步換掉裡面。"],
        "按綠旗，禮物和拐杖糖會慢慢掉下來，子彈打不到它們。",
        script="I_CLONE", lines=I_BASE, added=[5],
        back="★ 是要修改數字的地方；積木圖先省略「碰到小鳥」，下一步再看完整版。",
        explanation={"points": ["−2.5 比敵人的 −3 慢，比較容易接到。",
                                "道具是要給小鳥吃的，不能被子彈打掉，所以刪掉碰到子彈那段。"]}),
    step("4-4", 3, "改碰到小鳥：吃到加分", "道具", [
        "把「如果 碰到 小鳥 那麼」裡面原本的積木（生命 −1、播放咚、廣播遊戲結束）全部拖出來刪掉。",
        "裡面改放：播放音效 叮，再放「如果…那麼…否則」。",
        "條件：造型編號 = 1。成立：換成 +5、分數改變 5；否則：換成 +3、分數改變 3。",
        "最後放「等待 0.3 秒」和「分身刪除」。"],
        "按綠旗，接到禮物加 5 分、拐杖糖加 3 分，會飄出加分字樣；碰到道具不會扣命。",
        script="I_CLONE", lines=full("I_CLONE"), added=list(range(6, 18)),
        back="回到第 4-3 步的「分身掉落、吃到加分」；保留外框，換掉裡面的積木。",
        extra="costume-number",
        diagram=diag("item", "造型 1 禮物加 5 分，造型 2 拐杖糖加 3 分；先判斷編號，再換成加分字樣。"),
        explanation={"points": ["音效選單要重新選「叮」：道具角色裡沒有「咚」，複製來的選單會顯示錯的名字。",
                                "造型 1 號是禮物，所以編號 = 1 就加 5 分；否則就是 2 號拐杖糖，加 3 分。",
                                "一定要先判斷編號，再換成 +5 或 +3。換完造型編號就變了，會分不出原本是哪一種。"]}),
    step("4-5", 3, "完整測試、照表除錯", "全部角色", [
        "按綠旗從頭玩一次：移動、射擊、爆炸、扣命、吃道具、GAME OVER。",
        "有問題就對照下方除錯表。"],
        "全部功能都正常；重新按綠旗可以再玩一次。", kind="checkpoint", extra="debug"),
    step("4-6", 3, "選做挑戰", "自由選擇", [
        "先把完成版存好，再另存一份挑戰版。",
        "從下方選一個挑戰，每次只改一個地方，按綠旗比較。"],
        "挑戰是額外版本，不影響原本的作品。", kind="checkpoint", extra="challenge"),
    step("4-7", 3, "完成與存檔", "檔案", [
        "存成「聖誕射擊-完成版.sb3」。",
        "請同學試玩，聽聽他們的意見。"],
        "作品完成，可以重新打開、按綠旗再玩一次。", kind="checkpoint"),
]

stages = ["第一節｜小鳥移動與敵人分身", "第二節｜發射子彈與爆炸", "第三節｜生命與遊戲結束", "第四節｜道具加分與完成"]
meta = {
    "unit": "節課", "fitBlocks": True, "duration": "4 節課，每節 40 分鐘", "audience": "國小四年級",
    "lead": "先讓小鳥動、敵人掉，再射擊，最後完成生命、結束和道具。",
    "note": "學生已學過分身、廣播、換造型、偵測、變數與移動。示意圖中的箭頭與標籤是教學標記，不是遊戲內容。時間為估計，未完成可下節補作。",
    "sessionPlans": [
        {"title": stages[0], "minutes": 40, "goal": "小鳥左右移動、拍翅；兩種敵人從上面隨機掉下來。",
         "timing": ["打開起始專案 5 分", "小鳥初始化與移動 10 分", "拍翅 5 分", "敵人分身掉落 15 分", "測試存檔 5 分"],
         "carry": "沿用上一節作品。時間不足先完成主線，挑戰可留到課後。"},
        {"title": stages[1], "minutes": 40, "goal": "按空白鍵發射子彈；打中敵人會爆炸並加分。",
         "timing": ["複習 4 分", "子彈本體與發射 10 分", "子彈往上飛 8 分", "打中爆炸加分 12 分", "測試存檔 6 分"],
         "carry": "沿用上一節作品。時間不足先完成主線，挑戰可留到課後。"},
        {"title": stages[2], "minutes": 40, "goal": "被撞扣命；生命用完全部停下來，出現自己畫的 GAME OVER。",
         "timing": ["複習 3 分", "扣命與廣播 10 分", "各角色收到結束 10 分", "畫 GAME OVER 與程式 12 分", "測試存檔 5 分"],
         "carry": "內容最多的一節。GAME OVER 做不完可移到第四節開頭。"},
        {"title": stages[3], "minutes": 40, "goal": "從敵人複製程式改成道具，吃到加分；完整測試、挑戰與發表。",
         "timing": ["複習 3 分", "複製敵人程式、找不同 5 分", "修改成道具 17 分", "測試除錯 8 分", "挑戰與存檔 7 分"],
         "carry": "先讓學生找出道具和敵人的不同，再動手改，比照步驟拼更能理解每個積木。"}],
}

# ---------- 每節成果（顯示在「4 節課安排」） ----------
for plan, (o, c) in zip(meta["sessionPlans"], [
        ("小鳥會左右移動、拍翅膀；雪球怪和搗蛋烏鴉從上方隨機掉下來。還不能射擊，碰到敵人也不會怎樣。", "小鳥會動，敵人會掉"),
        ("按住空白鍵連續射擊，打中敵人會爆炸、發出聲音、加 1 分。被撞還不會扣命，遊戲不會結束。", "能打中敵人得分"),
        ("被撞會扣命；生命用完時全部停下、音樂停止，出現自己設計的 GAME OVER。已經是完整、可以重玩的遊戲。", "被撞 3 次會 GAME OVER"),
        ("禮物加 5 分、拐杖糖加 3 分，會飄出加分字樣；全部功能測試完成，可選做挑戰並互相試玩。", "吃道具會加分，全部功能正常")]):
    plan["outcome"], plan["checkpoint"] = o, c

# ---------- course.json ----------
course = {
    "id": "xmas-shooter", "version": 1, "title": "聖誕小鳥射擊",
    "summary": "左右移動、發射星星，打倒雪球怪和搗蛋烏鴉，接住禮物拿高分！",
    "audience": "國小四年級", "duration": "4 節課，每節 40 分鐘",
    "topics": ["分身", "廣播", "偵測與碰撞", "變數：分數與生命", "換造型", "隨機"],
    "cover": "assets/robin_1.svg", "project": "project.sb3", "lessonData": "lesson-data.js",
    "scripts": "scripts.json", "content": "content.json", "game": "game.html", "tutorial": "tutorial.html",
    "materials": {
        "characters": [["robin_1.svg", "小鳥｜造型 1"], ["robin_2.svg", "小鳥｜造型 2"],
                       ["snowball.svg", "敵人造型 1｜雪球怪"], ["crow.svg", "敵人造型 2｜搗蛋烏鴉"],
                       ["burst.svg", "敵人造型 3｜爆炸"], ["bullet.svg", "子彈｜星星"],
                       ["gift.svg", "道具造型 1｜禮物"], ["candy.svg", "道具造型 2｜拐杖糖"],
                       ["plus5.svg", "道具造型 3｜+5"], ["plus3.svg", "道具造型 4｜+3"]],
        "gameover": [["gameover_text.svg", "GAME OVER 範例｜學生自己設計"]],
    },
    "player": {"width": 480, "height": 360, "fps": 30, "turbo": False, "compiler": False, "interpolation": False},
    "startLabel": "⚑ 綠旗開始",
    "readyMessage": "按綠旗開始。← → 移動，按住空白鍵射擊。需使用鍵盤。",
    "runningMessage": "← → 移動、空白鍵射擊；被撞 3 次就結束。按綠旗重玩。",
    "stoppedMessage": "已停止。按綠旗或重新開始再玩一次。",
    "sourceNote": "本課的角色、背景、音效與背景音樂皆為本課程原創素材，可在課堂中自由使用與修改。",
    "scriptLabels": [lab for _, lab, _ in S],
    "keyboardInput": True,
}

course["targetIcons"] = {"小鳥": "robin_1.svg", "敵人": "snowball.svg", "子彈": "bullet.svg", "道具": "gift.svg",
                         "舞台": "xmas_day.svg", "GAME OVER": "gameover_icon.svg"}

# ---------- content.json（玩法說明、下載、除錯表、挑戰） ----------
game_info = ('<span class="tag">玩法筆記</span><h2>← → 移動，空白鍵射擊</h2><ol>'
             '<li>按綠旗開始，小鳥在畫面下方。</li><li>用 ← → 鍵左右移動，按住空白鍵發射星星。</li>'
             '<li>打中雪球怪或搗蛋烏鴉加 1 分。</li><li>接到禮物加 5 分，拐杖糖加 3 分。</li>'
             '<li>被敵人撞到扣 1 條命，3 條命用完就 GAME OVER；按綠旗重玩。</li></ol>'
             '<p>本課需使用鍵盤；手機可以閱讀教學，遊戲建議使用電腦。</p>'
             '<p class="note">遊戲頁播放的是完成版範例，GAME OVER 只是一行字的範例，學生會自己設計。</p>'
             '<p><a href="tutorial.html">跟著做 →</a></p>')
extras = (
    '<template id="starter-content"><h3>下載專案檔</h3>'
    '<p><a href="assets/xmas-shooter-starter.sb3" download>下載起始專案（素材與音樂已放好，沒有程式）</a></p>'
    '<p><a href="assets/xmas-shooter-complete.sb3" download>下載完成版（老師對照用）</a></p>'
    '<p class="note">起始專案已建立「分數」「生命」兩個變數，都是適用於所有角色。</p></template>'
    '<template id="gameover-content"><h3>設計小提醒</h3><ul>'
    '<li>字太小：用選取工具拉角落的小方塊放大。</li>'
    '<li>沒在畫面中間：回到造型分頁，把字拖到畫布正中間。</li>'
    '<li>可以多打一行「按綠旗再玩一次」，或用畫筆加裝飾。</li></ul></template>'
    '<template id="costume-number-content"><h3>造型編號是什麼？</h3><p>每個造型都有一個號碼，就是造型分頁裡左上角的數字。道具的造型是這樣排的：</p><div class="table-scroll"><table><thead><tr><th>編號</th><th>造型</th><th>用途</th></tr></thead><tbody><tr><td><strong>1</strong></td><td><img src="assets/gift.svg" alt="禮物" height="44"> 禮物</td><td>掉下來的道具</td></tr><tr><td><strong>2</strong></td><td><img src="assets/candy.svg" alt="拐杖糖" height="44"> 拐杖糖</td><td>掉下來的道具</td></tr><tr><td><strong>3</strong></td><td><img src="assets/plus5.svg" alt="+5" height="44"> +5</td><td>吃到禮物後顯示</td></tr><tr><td><strong>4</strong></td><td><img src="assets/plus3.svg" alt="+3" height="44"> +3</td><td>吃到拐杖糖後顯示</td></tr></tbody></table></div><p>分身一出現，會用「造型換成（隨機取數 1 到 2）」隨機變成 <strong>1 號禮物</strong>或 <strong>2 號拐杖糖</strong>。</p><p>小鳥吃到時，就用「<strong>造型編號 = 1</strong>」來問：「我是不是禮物？」</p><ul><li><strong>是</strong>：就是禮物 → 換成 +5，分數加 5。</li><li><strong>不是</strong>：那一定是 2 號拐杖糖 → 換成 +3，分數加 3。</li></ul><p class="note">順序很重要：一定要<strong>先判斷，再換成 +5 或 +3</strong>。一換成 +5，編號就變成 3 了，程式就分不出原本吃到的是哪一種。</p></template>'
    '<template id="debug-content"><h3>除錯檢查</h3><div class="table-scroll"><table><thead><tr><th>狀況</th><th>檢查</th></tr></thead><tbody>'
    '<tr><td>小鳥不會動</td><td>回到 1-4，兩個「如果」都要在重複無限次裡面。</td></tr>'
    '<tr><td>敵人不出現</td><td>回到 1-6、1-7：本體建立分身要在無限迴圈裡；分身要「顯示」。</td></tr>'
    '<tr><td>敵人一直堆在下面</td><td>回到 1-7，迴圈外面最下面要有「分身刪除」。</td></tr>'
    '<tr><td>子彈不會飛</td><td>回到 2-3，y 改變 10 要在重複直到裡面。</td></tr>'
    '<tr><td>打中了卻沒爆炸</td><td>回到 2-4，子彈碰到敵人要先等待 0.05 秒再刪除。</td></tr>'
    '<tr><td>一撞就扣好多命</td><td>回到 3-1，撞到小鳥的如果裡最後要有「分身刪除」。</td></tr>'
    '<tr><td>GAME OVER 沒出現</td><td>訊息名稱要一模一樣是「遊戲結束」；小鳥用「停止這個物件的其它程式」，不是停止全部。</td></tr>'
    '<tr><td>吃道具分數不對</td><td>回到 4-4，先判斷造型編號，再換成 +5 或 +3。</td></tr><tr><td>碰到道具會扣命</td><td>回到 4-4，「碰到小鳥」裡要換掉複製來的生命 −1 和廣播。</td></tr><tr><td>子彈會打掉道具</td><td>回到 4-3，刪掉複製來的「碰到子彈」那整段。</td></tr><tr><td>改到敵人的程式</td><td>修改前先看左下角選的是「道具」。</td></tr>'
    '<tr><td>沒有聲音</td><td>檢查喇叭與瀏覽器音量；播放音效要選在自己角色裡的音效。</td></tr>'
    '</tbody></table></div></template>'
    '<template id="challenge-content"><h3>選做挑戰｜另外存檔</h3>'
    '<details><summary>基礎：烏鴉掉得比較快</summary><p>在敵人的分身程式裡，用「如果 造型編號 = 2」讓烏鴉的 y 改變 −5。</p></details>'
    '<details><summary>進階：烏鴉得 2 分</summary><p>打中時，判斷造型編號：雪球怪加 1 分、烏鴉加 2 分。注意要在換成爆炸造型之前判斷。</p></details>'
    '<details><summary>創意：設計新的敵人或道具</summary><p>在造型分頁畫一個新造型，把隨機取數改成 1 到 3。爆炸造型要記得放在最後面。</p></details>'
    '</template>')

# ---------- 寫出 ----------
lesson = Lesson(COURSE_ID, SITE)
lesson.scripts = [(t, lab, c) for t, lab, c in S]
lesson.steps = lessons
assets = {f: os.path.join(ASSET_DIR, f) for f in os.listdir(ASSET_DIR) if f.endswith(".svg")}
assets["xmas-shooter-starter.sb3"] = os.path.join(PROJECTS, "射擊遊戲_起始專案.sb3")
assets["xmas-shooter-complete.sb3"] = os.path.join(PROJECTS, "射擊遊戲_完成版.sb3")
if os.path.abspath(SITE) == os.path.abspath(REPO):
    assets = {k: v for k, v in assets.items() if not os.path.abspath(v).startswith(os.path.abspath(lesson.dir))}
lesson.write(course, stages, meta, {"gameInfo": game_info, "extras": extras}, assets,
             os.path.join(PROJECTS, "射擊遊戲_完成版.sb3"))
print("已寫出", lesson.dir, "：", len(lessons), "步、", len(S), "段程式")
