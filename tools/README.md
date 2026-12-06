# Scratch 課程製作工具

這個資料夾是「做新課程」用的工具，**不影響網站運作**（網站只讀 `lessons/`、`shared/`、`vendor/`）。
下次請 Claude 做新課程時，可以直接說：

> 請讀 GitHub 上 wuguoguoweb/lesson-k8v42 的 tools/README.md，用這些工具做一個新課程：（遊戲類型、風格、節數、學生學過的概念）

## 適用範圍

工具本身**不限遊戲類型**（射擊、躲避、迷宮、接東西、Flappy、問答…都能用）；`examples/` 裡的射擊課只是完整範例。
做新類型的課程時，從 `examples/new_course_template.py`（空白範本）開始。

教學網頁的「程式小圖解」：`shared/lesson-diagram.js` 已有 `broadcast`（廣播）、`monitor`（變數顯示）、
`collision`（碰撞扣分）、`bounce`（碰邊反彈）、`flappy`、`shooter` 幾種；新類型的遊戲若需要專屬圖解，
就在那個檔案加一種新的 `kind`（只新增，不改舊的，其他課才不受影響）。

## 檔案

| 檔案 | 用途 |
|---|---|
| `scratch_svg.py` | 畫造型的小工具：`svg`、`st`（外框）、`face`（小臉）、`star_path`、`burst`；`text_svg` 把文字轉成路徑；`editor_safe` 把圓角轉成路徑 |
| `sb3.py` | 產生 .sb3／.sprite3：`Blocks` 拼積木、`Project` 放角色與素材並自動檢查；`python tools/sb3.py 作品.sb3` 可印出某個作品的所有程式 |
| `audio.py` | 原創音效（`sfx("pew"/"pop"/"hurt"/"ding"/"sad")`）與可無縫循環的背景音樂（`loop_song`） |
| `lesson_site.py` | 把一課寫成網站格式（`lessons/<課程id>/`），並登記到 `courses.json` |
| `check_site.py` | 用無頭瀏覽器檢查：課程首頁、教學頁每一步的積木圖與圖片、遊戲頁能載入 |
| `examples/xmas_shooter_projects.py` | 範例：重建「聖誕小鳥射擊」的起始專案與完成版 |
| `examples/xmas_shooter_lesson.py` | 範例：「聖誕小鳥射擊」網頁的全部內容（31 步、17 段程式、4 節課安排） |
| `examples/theme_art.py` | 範例：太空、海底主題的原創造型 |
| `examples/new_course_template.py` | **空白範本**：任何類型的新課程都從這裡開始 |

## 做新課程的流程

1. 複製 `examples/new_course_template.py`，填入素材、積木、步驟、課程安排與說明（可參考射擊課範例的完整寫法）。
2. 執行它 → 產生起始專案、完成版，並寫進 `lessons/<新id>/`。
3. `python tools/check_site.py <新id>` 檢查。
4. 上傳 `lessons/<新id>/`、`courses.json`（以及有改到的 `shared/` 檔案）。

需要：Python 3、`pip install numpy scipy fonttools playwright`、`playwright install chromium`、系統有 Noto Sans CJK 字型、`rsvg-convert`（預覽用）。

## 一定要注意

- **造型編輯器相容**：Scratch 的造型編輯器不支援圓角長方形（`rx`）與 `<text>`。打包時一律經過 `editor_safe`，文字用 `text_svg` 轉成路徑，否則「造型」和「遊戲畫面」會長得不一樣。
- **造型尺寸**：主角 260×220、中心 (130,110)、大小 35；敵人／道具 64×64、中心 (32,32)；子彈 24×42、中心 (12,14)；全螢幕 480×360、中心 (240,180)。
- **換風格時**：角色名稱、變數、廣播、音效名稱、造型順序（爆炸、+5、+3）都不要改，教學網頁才能共用。
- **常見陷阱**（已寫進教學與除錯表）：
  - 本體隱藏 → 分身也隱藏，要在「當分身產生」加「顯示」。
  - 子彈碰到敵人先等 0.05 秒再刪除。
  - 分身沒刪除會累積到 300 個上限。
  - 角色不能播放別的角色的音效。
  - 結束時用「停止這個物件的其它程式」，不用「停止全部」。
- **原創素材**：不畫既有卡通或遊戲角色。
- **修改 `shared/`、`courses.json` 時保留 CRLF 換行**，GitHub 上的差異才會最小。
