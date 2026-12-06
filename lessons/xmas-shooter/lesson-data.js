export const stages=["第一節｜小鳥移動與敵人分身", "第二節｜發射子彈與爆炸", "第三節｜生命與遊戲結束", "第四節｜道具加分與完成"];
export const tutorialMeta={
  "unit": "節課",
  "fitBlocks": true,
  "duration": "4 節課，每節 40 分鐘",
  "audience": "國小四年級",
  "lead": "先讓小鳥動、敵人掉，再射擊，最後完成生命、結束和道具。",
  "note": "學生已學過分身、廣播、換造型、偵測、變數與移動。示意圖中的箭頭與標籤是教學標記，不是遊戲內容。時間為估計，未完成可下節補作。",
  "sessionPlans": [
    {
      "title": "第一節｜小鳥移動與敵人分身",
      "minutes": 40,
      "goal": "小鳥左右移動、拍翅；兩種敵人從上面隨機掉下來。",
      "timing": [
        "打開起始專案 5 分",
        "小鳥初始化與移動 10 分",
        "拍翅 5 分",
        "敵人分身掉落 15 分",
        "測試存檔 5 分"
      ],
      "carry": "沿用上一節作品。時間不足先完成主線，挑戰可留到課後。"
    },
    {
      "title": "第二節｜發射子彈與爆炸",
      "minutes": 40,
      "goal": "按空白鍵發射子彈；打中敵人會爆炸並加分。",
      "timing": [
        "複習 4 分",
        "子彈本體與發射 10 分",
        "子彈往上飛 8 分",
        "打中爆炸加分 12 分",
        "測試存檔 6 分"
      ],
      "carry": "沿用上一節作品。時間不足先完成主線，挑戰可留到課後。"
    },
    {
      "title": "第三節｜生命與遊戲結束",
      "minutes": 40,
      "goal": "被撞扣命；生命用完全部停下來，出現自己畫的 GAME OVER。",
      "timing": [
        "複習 3 分",
        "扣命與廣播 10 分",
        "各角色收到結束 10 分",
        "畫 GAME OVER 與程式 12 分",
        "測試存檔 5 分"
      ],
      "carry": "內容最多的一節。GAME OVER 做不完可移到第四節開頭。"
    },
    {
      "title": "第四節｜道具加分與完成",
      "minutes": 40,
      "goal": "道具掉落，吃到加分；完整測試、挑戰與發表。",
      "timing": [
        "複習 3 分",
        "道具分身 12 分",
        "吃到加分 10 分",
        "測試除錯 8 分",
        "挑戰與存檔 7 分"
      ],
      "carry": "道具可當成「自己先試寫」的複習題。"
    }
  ]
};
export const lessons=[
  {
    "id": "1-1",
    "stage": 0,
    "title": "打開起始專案",
    "target": "檔案",
    "actions": [
      "下載下方的「起始專案」。",
      "在 Scratch 選「檔案 → 從你的電腦挑選」，打開剛下載的檔案。",
      "確認有小鳥、敵人、子彈、道具四個角色，舞台是聖誕白天。"
    ],
    "check": "四個角色都在，左上角看得到「分數」和「生命」。這一步不拼積木。",
    "kind": "prepare",
    "extra": "starter"
  },
  {
    "id": "1-2",
    "stage": 0,
    "title": "認識角色的造型",
    "target": "敵人 → 道具",
    "actions": [
      "點「敵人」，到「造型」分頁：1 雪球怪、2 搗蛋烏鴉、3 爆炸。",
      "點「道具」，造型依序是：1 禮物、2 拐杖糖、3 +5、4 +3。",
      "點舞台，看看老師已經寫好的背景音樂程式。"
    ],
    "check": "知道每個造型的編號；按綠旗會聽到音樂。",
    "script": 10,
    "lines": [
      0,
      1,
      2,
      3,
      4
    ],
    "requiresBlocks": true,
    "added": [],
    "material": "characters",
    "explanation": {
      "points": [
        "造型的編號很重要：之後會用「隨機取數 1 到 2」選敵人和道具的樣子。",
        "舞台的音樂程式已經寫好，這一課不用改。"
      ]
    }
  },
  {
    "id": "1-3",
    "stage": 0,
    "title": "綠旗：小鳥回到起點",
    "target": "小鳥",
    "actions": [
      "點「小鳥」，到「事件」拖出綠旗積木。",
      "到「變數」接上：分數設為 0、生命設為 3。",
      "到「動作」接上：定位到 x 0、y −125，再接「面朝 0 度」。",
      "到「外觀」接上「顯示」。"
    ],
    "check": "按綠旗，小鳥回到下方中間、頭朝上；分數 0、生命 3。",
    "script": 0,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2,
      3,
      4,
      5
    ],
    "explanation": {
      "points": [
        "每次按綠旗都要重新開始，所以分數和生命要先歸零、重設。",
        "面朝 0 度就是朝上，小鳥要往上射擊。"
      ]
    }
  },
  {
    "id": "1-4",
    "stage": 0,
    "title": "左右鍵移動",
    "target": "小鳥",
    "actions": [
      "在「顯示」下面接「控制：重複無限次」。",
      "迴圈裡放兩個「如果…那麼」。",
      "第一個：向右鍵被按下 → x 改變 7。",
      "第二個：向左鍵被按下 → x 改變 −7。"
    ],
    "check": "按綠旗，按住 ← → 鍵，小鳥會左右移動。",
    "script": 0,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      13
    ],
    "requiresBlocks": true,
    "added": [
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      13
    ],
    "back": "回到第 1-3 步的「綠旗、初始化與左右移動」；保留原積木，在星號位置新增。",
    "explanation": {
      "points": [
        "重複無限次：遊戲進行時要一直檢查有沒有按方向鍵。",
        "x 是左右，向右加、向左減。數字越大，小鳥跑越快。"
      ]
    }
  },
  {
    "id": "1-5",
    "stage": 0,
    "title": "拍拍翅膀",
    "target": "小鳥",
    "actions": [
      "在空白處再拖一個綠旗積木（第二段程式）。",
      "接上重複無限次；裡面放「造型換成下一個」和「等待 0.12 秒」。"
    ],
    "check": "按綠旗，小鳥一邊移動，一邊拍翅膀。",
    "script": 1,
    "lines": [
      0,
      1,
      2,
      3,
      4
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2,
      3,
      4
    ],
    "explanation": {
      "points": [
        "拍翅和移動要同時進行，所以分成兩段程式。",
        "如果不等待，造型換太快會看起來在閃。"
      ]
    }
  },
  {
    "id": "1-6",
    "stage": 0,
    "title": "敵人本體：製造分身",
    "target": "敵人",
    "actions": [
      "點「敵人」，拖出綠旗積木，接上「隱藏」和「等待 2 秒」。",
      "接上重複無限次。",
      "迴圈裡放「建立自己的分身」，再接「等待（隨機取數 0.6 到 1.3）秒」。"
    ],
    "check": "按綠旗，敵人本體不見了，畫面上也還看不到分身，這是正常的：分身會跟本體一樣是隱藏的。下一步讓分身顯示、往下掉。",
    "script": 4,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5,
      6
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2,
      3,
      4,
      5,
      6
    ],
    "explanation": {
      "points": [
        "本體像印章，自己藏起來，只負責一直蓋出分身。",
        "隨機等待讓敵人出現的時間不固定，玩家猜不到。"
      ]
    }
  },
  {
    "id": "1-7",
    "stage": 0,
    "title": "敵人分身往下掉",
    "target": "敵人",
    "actions": [
      "拖出「控制：當分身產生」。",
      "接上「造型換成（隨機取數 1 到 2）」。",
      "接上定位到 x（隨機取數 −200 到 200）、y 185，再接「顯示」。",
      "接上「重複直到 y 座標 < −170」，裡面放 y 改變 −3。",
      "迴圈外面、最下面接「分身刪除」。"
    ],
    "check": "按綠旗，雪球怪和烏鴉會從上面不同位置掉下來，到底就消失。",
    "script": 5,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5,
      21,
      22
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2,
      3,
      4,
      5,
      21,
      22
    ],
    "diagram": {
      "kind": "shooter",
      "scene": "falling",
      "background": "xmas_day.svg",
      "bird": "robin_1.svg",
      "enemies": [
        "snowball.svg",
        "crow.svg"
      ],
      "bullet": "bullet.svg",
      "burst": "burst.svg",
      "items": [
        "gift.svg",
        "candy.svg"
      ],
      "plus": [
        "plus5.svg",
        "plus3.svg"
      ],
      "over": "gameover_text.svg",
      "caption": "本體隱藏負責製造；分身從上方隨機位置出現、往下掉，到 y＜−170 就刪除。"
    },
    "explanation": {
      "points": [
        "y 變小就是往下走。",
        "掉到畫面最下面的分身要刪除，不然會越積越多，遊戲變慢。"
      ]
    }
  },
  {
    "id": "1-8",
    "stage": 0,
    "title": "第一節測試與存檔",
    "target": "檔案",
    "actions": [
      "按綠旗，用 ← → 移動小鳥，看敵人掉下來。",
      "選「檔案 → 下載到你的電腦」，存成「聖誕射擊-第一節.sb3」。"
    ],
    "check": "小鳥會移動、拍翅；敵人會掉下來。碰到敵人還不會怎樣。",
    "kind": "checkpoint"
  },
  {
    "id": "2-1",
    "stage": 1,
    "title": "子彈本體先藏起來",
    "target": "子彈",
    "actions": [
      "點「子彈」，拖出綠旗積木。",
      "接上「隱藏」，再接「音效：音量設為 40%」。"
    ],
    "check": "按綠旗，子彈本體不見了。",
    "script": 7,
    "lines": [
      0,
      1,
      2
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2
    ],
    "explanation": {
      "points": [
        "子彈本體跟敵人本體一樣，只負責被複製。",
        "子彈射得很頻繁，聲音小一點才不會太吵。"
      ]
    }
  },
  {
    "id": "2-2",
    "stage": 1,
    "title": "按空白鍵發射",
    "target": "小鳥",
    "actions": [
      "點「小鳥」，再拖一個綠旗積木（第三段程式）。",
      "接上重複無限次，裡面放「如果 空白鍵被按下 那麼」。",
      "如果裡面放「建立 子彈 的分身」和「等待 0.25 秒」。"
    ],
    "check": "按綠旗再按空白鍵，畫面上還看不到子彈，這是正常的：分身會跟本體一樣是隱藏的。下一步寫「當分身產生」讓它顯示、往上飛。",
    "script": 2,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5,
      6
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2,
      3,
      4,
      5,
      6
    ],
    "explanation": {
      "points": [
        "小鳥自己不會飛出去，而是叫「子彈」生出一個分身。",
        "等待 0.25 秒：按住空白鍵時，每 0.25 秒射一顆。",
        "分身會複製本體的樣子和狀態。本體是隱藏的，所以分身一開始也看不到，要在「當分身產生」裡加「顯示」。"
      ]
    }
  },
  {
    "id": "2-3",
    "stage": 1,
    "title": "子彈往上飛",
    "target": "子彈",
    "actions": [
      "點「子彈」，拖出「當分身產生」。",
      "接上「定位到 小鳥 位置」、「顯示」、「播放音效 咻」。",
      "接上「重複直到 y 座標 > 175」，裡面放 y 改變 10。",
      "迴圈外面、最下面接「分身刪除」。"
    ],
    "check": "按綠旗再按住空白鍵，星星會從小鳥身上一直往上飛。",
    "script": 8,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5,
      10,
      11
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2,
      3,
      4,
      5,
      10,
      11
    ],
    "explanation": {
      "points": [
        "子彈要從小鳥身上出發，所以先定位到小鳥的位置。",
        "y 改變 10 比敵人掉下來的 3 快很多。"
      ]
    }
  },
  {
    "id": "2-4",
    "stage": 1,
    "title": "子彈打到敵人就消失",
    "target": "子彈",
    "actions": [
      "在重複直到裡、y 改變 10 下面，放「如果 碰到 敵人 那麼」。",
      "裡面放「等待 0.05 秒」和「分身刪除」。"
    ],
    "check": "按綠旗射擊；子彈碰到敵人會消失（敵人下一步才會爆炸）。",
    "script": 8,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11
    ],
    "requiresBlocks": true,
    "added": [
      6,
      7,
      8,
      9
    ],
    "back": "回到第 2-3 步的「分身往上飛」；保留原積木，在星號位置新增。",
    "explanation": {
      "points": [
        "為什麼要先等 0.05 秒？如果子彈一碰到就消失，敵人可能還來不及偵測到子彈。",
        "多等一下下，敵人就有時間發現「我被打中了」。"
      ]
    }
  },
  {
    "id": "2-5",
    "stage": 1,
    "title": "敵人被打中：爆炸、加分",
    "target": "敵人",
    "actions": [
      "點「敵人」，回到「當分身產生」那段。",
      "在重複直到裡、y 改變 −3 下面，放「如果 碰到 子彈 那麼」。",
      "裡面依序放：分數改變 1、播放音效 啵、造型換成 爆炸、等待 0.2 秒、分身刪除。"
    ],
    "check": "按綠旗射擊；打中的敵人會爆炸、發出聲音，分數加 1。",
    "script": 5,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      21,
      22
    ],
    "requiresBlocks": true,
    "added": [
      6,
      7,
      8,
      9,
      10,
      11,
      12
    ],
    "back": "回到第 1-7 步的「分身掉落、被打中、撞到小鳥」；保留原積木，在星號位置新增。",
    "diagram": {
      "kind": "shooter",
      "scene": "hit",
      "background": "xmas_day.svg",
      "bird": "robin_1.svg",
      "enemies": [
        "snowball.svg",
        "crow.svg"
      ],
      "bullet": "bullet.svg",
      "burst": "burst.svg",
      "items": [
        "gift.svg",
        "candy.svg"
      ],
      "plus": [
        "plus5.svg",
        "plus3.svg"
      ],
      "over": "gameover_text.svg",
      "caption": "子彈往上飛，碰到敵人；敵人換成爆炸造型、分數加 1，再刪除分身。"
    },
    "explanation": {
      "points": [
        "先換成爆炸造型停 0.2 秒，玩家才看得到爆炸。",
        "分數適用於所有角色，所以敵人也能幫忙加分。"
      ]
    }
  },
  {
    "id": "2-6",
    "stage": 1,
    "title": "第二節測試與存檔",
    "target": "檔案",
    "actions": [
      "按綠旗，左右移動並射擊，看分數有沒有增加。",
      "存成「聖誕射擊-第二節.sb3」。"
    ],
    "check": "能射擊、打中會爆炸加分。被敵人撞到還不會扣命。",
    "kind": "checkpoint"
  },
  {
    "id": "3-1",
    "stage": 2,
    "title": "撞到小鳥：扣一條命",
    "target": "敵人",
    "actions": [
      "回到敵人的分身程式，在「打中」的如果下面，再放「如果 碰到 小鳥 那麼」。",
      "裡面放：生命改變 −1、播放音效 咚、分身刪除。"
    ],
    "check": "按綠旗，故意被敵人撞到；生命會減 1，撞到的敵人消失。",
    "script": 5,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      13,
      14,
      15,
      19,
      20,
      21,
      22
    ],
    "requiresBlocks": true,
    "added": [
      13,
      14,
      15,
      19,
      20
    ],
    "back": "回到第 2-5 步的「分身掉落、被打中、撞到小鳥」；保留原積木，在星號位置新增。",
    "explanation": {
      "points": [
        "撞到後要刪除分身，不然它會黏在小鳥身上一直扣命。",
        "爆炸時不會多扣命：敵人在「打中」的如果裡等 0.2 秒，等完就刪除，不會走到這一段。"
      ]
    }
  },
  {
    "id": "3-2",
    "stage": 2,
    "title": "生命用完：廣播遊戲結束",
    "target": "敵人",
    "actions": [
      "在「生命改變 −1」和「播放音效 咚」下面，放「如果 生命 < 1 那麼」。",
      "裡面放「事件：廣播訊息」，建立新訊息「遊戲結束」。"
    ],
    "check": "按綠旗，被撞 3 次後會送出「遊戲結束」；接收的程式下一步才做，所以遊戲還會繼續。",
    "script": 5,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      13,
      14,
      15,
      16,
      17,
      18,
      19,
      20,
      21,
      22
    ],
    "requiresBlocks": true,
    "added": [
      16,
      17,
      18
    ],
    "back": "回到第 3-1 步的「分身掉落、被打中、撞到小鳥」；保留原積木，在星號位置新增。",
    "diagram": {
      "kind": "shooter",
      "scene": "life",
      "background": "xmas_day.svg",
      "bird": "robin_1.svg",
      "enemies": [
        "snowball.svg",
        "crow.svg"
      ],
      "bullet": "bullet.svg",
      "burst": "burst.svg",
      "items": [
        "gift.svg",
        "candy.svg"
      ],
      "plus": [
        "plus5.svg",
        "plus3.svg"
      ],
      "over": "gameover_text.svg",
      "caption": "被撞到時生命減 1；生命小於 1 就廣播「遊戲結束」，所有角色一起收工。"
    },
    "explanation": {
      "points": [
        "遊戲結束時很多角色都要做事，用廣播一次通知全部。"
      ]
    }
  },
  {
    "id": "3-3",
    "stage": 2,
    "title": "敵人收到結束就停",
    "target": "敵人",
    "actions": [
      "在敵人的空白處拖出「當收到訊息 遊戲結束」。",
      "接上「停止 這個物件的其它程式」，再接「分身刪除」。"
    ],
    "check": "被撞 3 次後，敵人不再出現，畫面上的敵人消失。",
    "script": 6,
    "lines": [
      0,
      1,
      2
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2
    ],
    "explanation": {
      "points": [
        "本體停止製造新敵人；分身收到後自己刪除。",
        "分身刪除對本體沒有作用，所以本體不會被刪掉。"
      ]
    }
  },
  {
    "id": "3-4",
    "stage": 2,
    "title": "小鳥收到結束就停",
    "target": "小鳥",
    "actions": [
      "點「小鳥」，拖出「當收到訊息 遊戲結束」。",
      "接上「停止 這個物件的其它程式」。"
    ],
    "check": "結束後，小鳥不能再移動和射擊。",
    "script": 3,
    "lines": [
      0,
      1
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1
    ],
    "explanation": {
      "points": [
        "為什麼不用「停止全部」？它會把 GAME OVER 畫面的程式也停掉，畫面就出不來了。"
      ]
    }
  },
  {
    "id": "3-5",
    "stage": 2,
    "title": "子彈收到結束就消失",
    "target": "子彈",
    "actions": [
      "點「子彈」，拖出「當收到訊息 遊戲結束」。",
      "接上「分身刪除」。"
    ],
    "check": "結束後，還在飛的星星全部消失。",
    "script": 9,
    "lines": [
      0,
      1
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1
    ]
  },
  {
    "id": "3-6",
    "stage": 2,
    "title": "舞台收到結束就停音樂",
    "target": "舞台",
    "actions": [
      "點右下角的舞台，拖出「當收到訊息 遊戲結束」。",
      "接上「停止 這個物件的其它程式」和「停播所有音效」。"
    ],
    "check": "結束時音樂停下來。",
    "script": 11,
    "lines": [
      0,
      1,
      2
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2
    ]
  },
  {
    "id": "3-7",
    "stage": 2,
    "title": "自己畫 GAME OVER",
    "target": "新角色",
    "actions": [
      "滑鼠移到角色區右下角，選「繪畫」，新增空白角色。",
      "用「T」文字工具打 GAME OVER，換喜歡的顏色和字型。",
      "用選取工具把字放大，拖到畫布正中間。",
      "把角色名稱改成「GAME OVER」。"
    ],
    "check": "有一個寫著 GAME OVER 的新角色。可以自由設計，下面是範例。",
    "kind": "prepare",
    "material": "gameover",
    "extra": "gameover"
  },
  {
    "id": "3-8",
    "stage": 2,
    "title": "GAME OVER：開始時隱藏",
    "target": "GAME OVER",
    "actions": [
      "點 GAME OVER 角色，拖出綠旗積木。",
      "接上「隱藏」和「定位到 x 0、y 0」。"
    ],
    "check": "按綠旗，GAME OVER 不見了。",
    "script": 12,
    "lines": [
      0,
      1,
      2
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2
    ]
  },
  {
    "id": "3-9",
    "stage": 2,
    "title": "GAME OVER：收到結束就出現",
    "target": "GAME OVER",
    "actions": [
      "拖出「當收到訊息 遊戲結束」。",
      "接上「圖層移到 最上 層」和「顯示」。"
    ],
    "check": "被撞 3 次後，畫面中間出現 GAME OVER。",
    "script": 13,
    "lines": [
      0,
      1,
      2
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2
    ],
    "explanation": {
      "points": [
        "移到最上層：一定要蓋在小鳥和敵人上面，才不會被擋住。"
      ]
    }
  },
  {
    "id": "3-10",
    "stage": 2,
    "title": "第三節測試與存檔",
    "target": "檔案",
    "actions": [
      "按綠旗，故意被撞 3 次，看所有角色有沒有停下來、GAME OVER 有沒有出現。",
      "存成「聖誕射擊-第三節.sb3」。"
    ],
    "check": "完整的遊戲結束流程完成了。",
    "kind": "checkpoint"
  },
  {
    "id": "4-1",
    "stage": 3,
    "title": "道具本體：製造分身",
    "target": "道具",
    "actions": [
      "點「道具」，拖出綠旗積木，接上「隱藏」和「等待 4 秒」。",
      "接上重複無限次；裡面放建立自己的分身、等待（隨機取數 3 到 5）秒。"
    ],
    "check": "按綠旗，道具本體不見了。",
    "script": 14,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5,
      6
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2,
      3,
      4,
      5,
      6
    ],
    "explanation": {
      "points": [
        "跟敵人一樣，只是出現得比較少。道具太多就沒挑戰性了。"
      ]
    }
  },
  {
    "id": "4-2",
    "stage": 3,
    "title": "道具往下掉",
    "target": "道具",
    "actions": [
      "拖出「當分身產生」，跟敵人一樣：造型隨機 1 到 2、定位到隨機 x 和 y 185、顯示。",
      "接上重複直到 y 座標 < −170，裡面放 y 改變 −2.5。",
      "最下面接分身刪除。"
    ],
    "check": "按綠旗，禮物和拐杖糖會慢慢掉下來。",
    "script": 15,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5,
      18,
      19
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2,
      3,
      4,
      5,
      18,
      19
    ],
    "explanation": {
      "points": [
        "−2.5 比敵人的 −3 慢，比較容易接到。",
        "可以先自己試著寫，再對照積木圖。"
      ]
    }
  },
  {
    "id": "4-3",
    "stage": 3,
    "title": "吃到道具：加分",
    "target": "道具",
    "actions": [
      "在迴圈裡、y 改變下面，放「如果 碰到 小鳥 那麼」。",
      "裡面先放「播放音效 叮」，再放「如果…那麼…否則」。",
      "條件：造型編號 < 2。成立：換成 +5、分數改變 5；否則：換成 +3、分數改變 3。",
      "最後放「等待 0.3 秒」和「分身刪除」。"
    ],
    "check": "按綠旗，接到禮物加 5 分、拐杖糖加 3 分，會飄出加分字樣。",
    "script": 15,
    "lines": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      13,
      14,
      15,
      16,
      17,
      18,
      19
    ],
    "requiresBlocks": true,
    "added": [
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      13,
      14,
      15,
      16,
      17
    ],
    "back": "回到第 4-2 步的「分身掉落、吃到加分」；保留原積木，在星號位置新增。",
    "diagram": {
      "kind": "shooter",
      "scene": "item",
      "background": "xmas_day.svg",
      "bird": "robin_1.svg",
      "enemies": [
        "snowball.svg",
        "crow.svg"
      ],
      "bullet": "bullet.svg",
      "burst": "burst.svg",
      "items": [
        "gift.svg",
        "candy.svg"
      ],
      "plus": [
        "plus5.svg",
        "plus3.svg"
      ],
      "over": "gameover_text.svg",
      "caption": "造型 1 禮物加 5 分，造型 2 拐杖糖加 3 分；先判斷編號，再換成加分字樣。"
    },
    "explanation": {
      "points": [
        "編號小於 2 就是 1 號（禮物），否則就是 2 號（拐杖糖）。",
        "一定要先判斷編號，再換成 +5 或 +3。換完造型編號就變了，會分不出原本是哪一種。"
      ]
    }
  },
  {
    "id": "4-4",
    "stage": 3,
    "title": "道具收到結束就停",
    "target": "道具",
    "actions": [
      "拖出「當收到訊息 遊戲結束」。",
      "接上「停止 這個物件的其它程式」和「分身刪除」。"
    ],
    "check": "結束後，畫面上的道具消失，也不再掉新的。",
    "script": 16,
    "lines": [
      0,
      1,
      2
    ],
    "requiresBlocks": true,
    "added": [
      0,
      1,
      2
    ]
  },
  {
    "id": "4-5",
    "stage": 3,
    "title": "完整測試、照表除錯",
    "target": "全部角色",
    "actions": [
      "按綠旗從頭玩一次：移動、射擊、爆炸、扣命、吃道具、GAME OVER。",
      "有問題就對照下方除錯表。"
    ],
    "check": "全部功能都正常；重新按綠旗可以再玩一次。",
    "kind": "checkpoint",
    "extra": "debug"
  },
  {
    "id": "4-6",
    "stage": 3,
    "title": "選做挑戰",
    "target": "自由選擇",
    "actions": [
      "先把完成版存好，再另存一份挑戰版。",
      "從下方選一個挑戰，每次只改一個地方，按綠旗比較。"
    ],
    "check": "挑戰是額外版本，不影響原本的作品。",
    "kind": "checkpoint",
    "extra": "challenge"
  },
  {
    "id": "4-7",
    "stage": 3,
    "title": "完成與存檔",
    "target": "檔案",
    "actions": [
      "存成「聖誕射擊-完成版.sb3」。",
      "請同學試玩，聽聽他們的意見。"
    ],
    "check": "作品完成，可以重新打開、按綠旗再玩一次。",
    "kind": "checkpoint"
  }
];
export function lessonCode(l,scripts,marked=false){if(l.script===undefined)return '';const source=scripts[l.script].code.split('\n');return l.lines.map(i=>(l.overrides?.[i]||source[i])+(marked&&l.added.includes(i)&&source[i]!=='結束'?' // ★ 新增':'')).join('\n');}
