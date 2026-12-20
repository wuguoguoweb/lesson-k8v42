"""範例：用 tools 重建「聖誕小鳥射擊」的起始專案與完成版。

執行：python tools/examples/xmas_shooter_projects.py
輸出：tools/_out/射擊遊戲_起始專案.sb3、射擊遊戲_完成版.sb3
做新課程時：複製這個檔案，換掉素材與積木即可。
"""
import os, sys, zipfile, json, io
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from sb3 import Blocks, Project
from audio import sfx, save_wav

REPO = os.path.dirname(os.path.dirname(HERE))
A = os.path.join(REPO, "lessons", "xmas-shooter", "assets")
OUT = os.path.join(REPO, "tools", "_out")
os.makedirs(OUT, exist_ok=True)


def svg(name):
    return open(os.path.join(A, name)).read()


def wav(kind):
    p = save_wav(os.path.join(OUT, f"{kind}.wav"), sfx(kind))
    return open(p, "rb").read()


# 背景音樂沿用現有作品裡的〈雪夜叮噹〉（新課程可用 audio.loop_song 產生）
z = zipfile.ZipFile(os.path.join(REPO, "lessons", "xmas-shooter", "project.sb3"))
stage_json = json.loads(z.read("project.json"))["targets"][0]
MUSIC = z.read(stage_json["sounds"][0]["md5ext"])

SCORE, LIFE, OVER = ("分數", "var_score"), ("生命", "var_life"), ("遊戲結束", "bc_over")


def build(complete):
    # ----- 舞台 -----
    S = Blocks("s")
    S.chain(S.hat_flag(30, 30), S.add("sound_setvolumeto", {"VOLUME": ("num", 40)}),
            S.forever(S.add("sound_playuntildone", {"SOUND_MENU": ("menu", S.menu("sound_sounds_menu", "SOUND_MENU", "雪夜叮噹"))})))
    if complete:
        S.chain(S.hat_recv(*OVER, 30, 220), S.stop_others(), S.add("sound_stopallsounds"))

    # ----- 小鳥（起始專案已預先寫好：初始化、拍翅、發射） -----
    P = Blocks("p")
    move = [P.forever(P.if_(P.key("right arrow"), P.add("motion_changexby", {"DX": ("num", 7)})),
                      P.if_(P.key("left arrow"), P.add("motion_changexby", {"DX": ("num", -7)})))] if complete else []
    P.chain(P.hat_flag(30, 30), P.setvar(*SCORE, 0), P.setvar(*LIFE, 3), P.goto_xy(0, -125),
            P.add("motion_pointindirection", {"DIRECTION": ("angle", 0)}), P.add("looks_show"), *move)
    P.chain(P.hat_flag(420, 30), P.forever(P.add("looks_nextcostume"), P.wait(0.12)))
    P.chain(P.hat_flag(420, 200), P.forever(P.if_(P.key("space"), P.clone_of("子彈"), P.wait(0.25))))
    if complete:
        P.chain(P.hat_recv(*OVER, 30, 420), P.stop_others())

    # ----- 子彈 -----
    B = Blocks("b")
    B.chain(B.hat_flag(30, 30), B.add("looks_hide"), B.add("sound_setvolumeto", {"VOLUME": ("num", 40)}))
    if complete:
        B.chain(B.hat_clone(30, 150), B.goto_sprite("小鳥"), B.add("looks_show"), B.play("咻"),
                B.until(B.cmp("operator_gt", B.add("motion_yposition"), 175),
                        B.add("motion_changeyby", {"DY": ("num", 10)}),
                        B.if_(B.touching("敵人"), B.wait(0.05), B.delete_clone())),
                B.delete_clone())
        B.chain(B.hat_recv(*OVER, 420, 30), B.delete_clone())

    E, I, O = Blocks("e"), Blocks("i"), Blocks("o")
    if complete:
        # ----- 敵人 -----
        E.chain(E.hat_flag(30, 30), E.add("looks_hide"), E.wait(2), E.forever(E.clone_of(), E.wait_rep(E.random(0.6, 1.3))))
        E.chain(E.hat_clone(30, 200), E.costume_random(1, 2, "雪球怪"), E.goto_xy(E.random(-200, 200), 185), E.add("looks_show"),
                E.until(E.cmp("operator_lt", E.add("motion_yposition"), -170),
                        E.add("motion_changeyby", {"DY": ("num", -3)}),
                        E.if_(E.touching("子彈"), E.changevar(*SCORE, 1), E.play("啵"), E.costume_to("爆炸"), E.wait(0.2), E.delete_clone()),
                        E.if_(E.touching("小鳥"), E.changevar(*LIFE, -1), E.play("咚"),
                              E.if_(E.cmp("operator_lt", None, 1, LIFE), E.broadcast(*OVER)), E.delete_clone())),
                E.delete_clone())
        E.chain(E.hat_recv(*OVER, 560, 30), E.stop_others(), E.delete_clone())
        # ----- 道具 -----
        I.chain(I.hat_flag(30, 30), I.add("looks_hide"), I.wait(4), I.forever(I.clone_of(), I.wait_rep(I.random(3, 5))))
        cnum = I.add("looks_costumenumbername", fields={"NUMBER_NAME": ["number", None]})
        eat = I.if_else(I.cmp("operator_equals", cnum, 1), [I.costume_to("+5"), I.changevar(*SCORE, 5)],
                        [I.costume_to("+3"), I.changevar(*SCORE, 3)])
        I.chain(I.hat_clone(30, 200), I.costume_random(1, 2, "禮物"), I.goto_xy(I.random(-200, 200), 185), I.add("looks_show"),
                I.until(I.cmp("operator_lt", I.add("motion_yposition"), -170),
                        I.add("motion_changeyby", {"DY": ("num", -2.5)}),
                        I.if_(I.touching("小鳥"), I.play("叮"), eat, I.wait(0.3), I.delete_clone())),
                I.delete_clone())
        I.chain(I.hat_recv(*OVER, 560, 30), I.stop_others(), I.delete_clone())
        # ----- GAME OVER（學生自己畫；完成版放範例） -----
        O.chain(O.hat_flag(30, 30), O.add("looks_hide"), O.goto_xy(0, 0))
        O.chain(O.hat_recv(*OVER, 30, 160), O.add("looks_gotofrontback", fields={"FRONT_BACK": ["front", None]}), O.add("looks_show"))

    proj = Project()
    proj.stage([("聖誕白天", svg("xmas_day.svg"))], [("雪夜叮噹", MUSIC)], S.b,
               variables={"var_score": ["分數", 0], "var_life": ["生命", 3]}, broadcasts={"bc_over": "遊戲結束"} if complete else {})
    proj.sprite("敵人", [("雪球怪", svg("snowball.svg"), 32, 32), ("搗蛋烏鴉", svg("crow.svg"), 32, 32), ("爆炸", svg("burst.svg"), 32, 32)],
                [("啵", wav("pop")), ("咚", wav("hurt"))], E.b, 0, 140)
    proj.sprite("子彈", [("星星子彈", svg("bullet.svg"), 12, 14)], [("咻", wav("pew"))], B.b, 0, -60, visible=False)
    proj.sprite("道具", [("禮物", svg("gift.svg"), 32, 32), ("拐杖糖", svg("candy.svg"), 32, 32),
                       ("+5", svg("plus5.svg"), 32, 32), ("+3", svg("plus3.svg"), 32, 32)], [("叮", wav("ding"))], I.b, 160, 120)
    proj.sprite("小鳥", [("小鳥1", svg("robin_1.svg"), 130, 110), ("小鳥2", svg("robin_2.svg"), 130, 110)],
                [("咚", wav("hurt"))], P.b, 0, -125, size=35, direction=0)
    if complete:
        proj.sprite("GAME OVER", [("GAME OVER", svg("gameover_text.svg"), 240, 180)], [], O.b, visible=False)
    proj.show_variable("var_score", "分數", 5)
    proj.show_variable("var_life", "生命", 32)
    name = "射擊遊戲_完成版.sb3" if complete else "射擊遊戲_起始專案.sb3"
    return proj.save(os.path.join(OUT, name))


if __name__ == "__main__":
    print(build(False))
    print(build(True))
