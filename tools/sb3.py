"""產生 Scratch 3 專案檔（.sb3）與角色檔（.sprite3）。

用法摘要：
    from sb3 import Blocks, Project
    P = Blocks("p")                       # 每個角色一個 Blocks，前綴不可重複
    P.chain(P.hat_flag(30, 30), P.setvar("分數", "var_score", 0), P.forever(...))
    proj = Project()
    proj.stage(backdrops=[("背景", svg_text)], sounds=[("音樂", wav_bytes)], blocks=S.b,
               variables={"var_score": ["分數", 0]}, broadcasts={"bc_over": "遊戲結束"})
    proj.sprite("小鳥", costumes=[("小鳥1", svg_text, 130, 110)], sounds=[("咚", wav_bytes)], blocks=P.b, size=35)
    proj.save("作品.sb3")                  # 會自動檢查積木連結與素材
"""
import json, hashlib, zipfile, wave, io
from scratch_svg import editor_safe


class Blocks:
    def __init__(self, prefix):
        self.b, self.n, self.p = {}, 0, prefix

    def add(self, op, inputs=None, fields=None, shadow=False, top=False, x=0, y=0, mutation=None):
        """inputs 的值：("num", 5) ("angle", 90) ("text", "嗨") ("bc", 名稱, id)
        ("var", 名稱, id, 是否文字欄) ("rep", 積木id) ("rept", 積木id) ("repmenu", 積木id, 選單id)
        ("bool", 積木id) ("sub", 第一個積木id) ("menu", 選單id)"""
        self.n += 1
        bid = f"{self.p}{self.n}"
        blk = {"opcode": op, "next": None, "parent": None, "inputs": {}, "fields": fields or {}, "shadow": shadow, "topLevel": top}
        if top:
            blk.update(x=x, y=y)
        if mutation:
            blk["mutation"] = mutation
        self.b[bid] = blk
        for k, v in (inputs or {}).items():
            kind = v[0]
            if kind == "num":
                blk["inputs"][k] = [1, [4, str(v[1])]]
            elif kind == "angle":
                blk["inputs"][k] = [1, [8, str(v[1])]]
            elif kind == "text":
                blk["inputs"][k] = [1, [10, str(v[1])]]
            elif kind == "bc":
                blk["inputs"][k] = [1, [11, v[1], v[2]]]
            elif kind == "var":
                blk["inputs"][k] = [3, [12, v[1], v[2]], [10, ""] if v[3] else [4, "0"]]
            elif kind in ("rep", "rept"):
                blk["inputs"][k] = [3, v[1], [4, "0"] if kind == "rep" else [10, ""]]
                self.b[v[1]]["parent"] = bid
            elif kind == "repmenu":
                blk["inputs"][k] = [3, v[1], v[2]]
                self.b[v[1]]["parent"] = self.b[v[2]]["parent"] = bid
            elif kind in ("bool", "sub"):
                blk["inputs"][k] = [2, v[1]]
                self.b[v[1]]["parent"] = bid
            elif kind == "menu":
                blk["inputs"][k] = [1, v[1]]
                self.b[v[1]]["parent"] = bid
        return bid

    def chain(self, *ids):
        ids = [i for i in ids if i]
        for a, c in zip(ids, ids[1:]):
            self.b[a]["next"], self.b[c]["parent"] = c, a
        return ids[0]

    # ----- 常用積木 -----
    def menu(self, op, field, value):
        return self.add(op, fields={field: [value, None]}, shadow=True)

    def hat_flag(self, x=0, y=0):
        return self.add("event_whenflagclicked", top=True, x=x, y=y)

    def hat_clone(self, x=0, y=0):
        return self.add("control_start_as_clone", top=True, x=x, y=y)

    def hat_recv(self, name, bid, x=0, y=0):
        return self.add("event_whenbroadcastreceived", fields={"BROADCAST_OPTION": [name, bid]}, top=True, x=x, y=y)

    def hat_key(self, key, x=0, y=0):
        return self.add("event_whenkeypressed", fields={"KEY_OPTION": [key, None]}, top=True, x=x, y=y)

    def broadcast(self, name, bid):
        return self.add("event_broadcast", {"BROADCAST_INPUT": ("bc", name, bid)})

    def forever(self, *body):
        return self.add("control_forever", {"SUBSTACK": ("sub", self.chain(*body))})

    def repeat(self, n, *body):
        return self.add("control_repeat", {"TIMES": ("num", n), "SUBSTACK": ("sub", self.chain(*body))})

    def until(self, cond, *body):
        return self.add("control_repeat_until", {"CONDITION": ("bool", cond), "SUBSTACK": ("sub", self.chain(*body))})

    def if_(self, cond, *body):
        return self.add("control_if", {"CONDITION": ("bool", cond), "SUBSTACK": ("sub", self.chain(*body))})

    def if_else(self, cond, yes, no):
        return self.add("control_if_else", {"CONDITION": ("bool", cond), "SUBSTACK": ("sub", self.chain(*yes)),
                                            "SUBSTACK2": ("sub", self.chain(*no))})

    def wait(self, s):
        return self.add("control_wait", {"DURATION": ("num", s)})

    def wait_rep(self, rep):
        return self.add("control_wait", {"DURATION": ("rep", rep)})

    def stop_others(self):
        return self.add("control_stop", fields={"STOP_OPTION": ["other scripts in sprite", None]},
                        mutation={"tagName": "mutation", "children": [], "hasnext": "true"})

    def clone_of(self, who="_myself_"):
        return self.add("control_create_clone_of", {"CLONE_OPTION": ("menu", self.menu("control_create_clone_of_menu", "CLONE_OPTION", who))})

    def delete_clone(self):
        return self.add("control_delete_this_clone")

    def key(self, k):
        return self.add("sensing_keypressed", {"KEY_OPTION": ("menu", self.menu("sensing_keyoptions", "KEY_OPTION", k))})

    def touching(self, name):
        return self.add("sensing_touchingobject", {"TOUCHINGOBJECTMENU": ("menu", self.menu("sensing_touchingobjectmenu", "TOUCHINGOBJECTMENU", name))})

    def random(self, a, b):
        return self.add("operator_random", {"FROM": ("num", a), "TO": ("num", b)})

    def cmp(self, op, rep, value, var=None):
        """op: operator_lt / operator_gt / operator_equals；左邊放積木 rep，或 var=(名稱, id)。"""
        a = ("rept", rep) if rep else ("var",) + tuple(var) + (True,)
        return self.add(op, {"OPERAND1": a, "OPERAND2": ("text", value)})

    def setvar(self, name, vid, val):
        return self.add("data_setvariableto", {"VALUE": ("text", val)}, fields={"VARIABLE": [name, vid]})

    def changevar(self, name, vid, val):
        return self.add("data_changevariableby", {"VALUE": ("num", val)}, fields={"VARIABLE": [name, vid]})

    def play(self, sound):
        return self.add("sound_play", {"SOUND_MENU": ("menu", self.menu("sound_sounds_menu", "SOUND_MENU", sound))})

    def costume_to(self, name):
        return self.add("looks_switchcostumeto", {"COSTUME": ("menu", self.menu("looks_costume", "COSTUME", name))})

    def costume_random(self, a, b, first_name):
        return self.add("looks_switchcostumeto", {"COSTUME": ("repmenu", self.random(a, b), self.menu("looks_costume", "COSTUME", first_name))})

    def goto_xy(self, x, y):
        X = ("rep", x) if isinstance(x, str) else ("num", x)
        Y = ("rep", y) if isinstance(y, str) else ("num", y)
        return self.add("motion_gotoxy", {"X": X, "Y": Y})

    def goto_sprite(self, name):
        return self.add("motion_goto", {"TO": ("menu", self.menu("motion_goto_menu", "TO", name))})


def _wav_samples(data):
    with wave.open(io.BytesIO(data)) as w:
        return w.getframerate(), w.getnframes()


class Project:
    def __init__(self):
        self.targets, self.files, self.monitors = [], {}, []

    def _costume(self, name, svg_text, cx, cy):
        data = editor_safe(svg_text)
        md5 = hashlib.md5(data).hexdigest()
        self.files[f"{md5}.svg"] = data
        return {"name": name, "bitmapResolution": 1, "dataFormat": "svg", "assetId": md5,
                "md5ext": f"{md5}.svg", "rotationCenterX": cx, "rotationCenterY": cy}

    def _sound(self, name, wav_bytes):
        md5 = hashlib.md5(wav_bytes).hexdigest()
        self.files[f"{md5}.wav"] = wav_bytes
        rate, n = _wav_samples(wav_bytes)
        return {"name": name, "assetId": md5, "dataFormat": "wav", "format": "", "rate": rate,
                "sampleCount": n, "md5ext": f"{md5}.wav"}

    def stage(self, backdrops, sounds=(), blocks=None, variables=None, broadcasts=None):
        self.targets.insert(0, {"isStage": True, "name": "Stage", "variables": variables or {}, "lists": {},
                                "broadcasts": broadcasts or {}, "blocks": blocks or {}, "comments": {}, "currentCostume": 0,
                                "costumes": [self._costume(n, s, 240, 180) for n, s in backdrops],
                                "sounds": [self._sound(n, d) for n, d in sounds], "volume": 100, "layerOrder": 0,
                                "tempo": 60, "videoTransparency": 50, "videoState": "on", "textToSpeechLanguage": None})

    def sprite(self, name, costumes, sounds=(), blocks=None, x=0, y=0, size=100, direction=90, visible=True, variables=None):
        """costumes: [(名稱, svg, 中心x, 中心y)]"""
        self.targets.append({"isStage": False, "name": name, "variables": variables or {}, "lists": {}, "broadcasts": {},
                             "blocks": blocks or {}, "comments": {}, "currentCostume": 0,
                             "costumes": [self._costume(*c) for c in costumes],
                             "sounds": [self._sound(n, d) for n, d in sounds], "volume": 100,
                             "layerOrder": len([t for t in self.targets if not t["isStage"]]) + 1, "visible": visible,
                             "x": x, "y": y, "size": size, "direction": direction, "draggable": False, "rotationStyle": "all around"})

    def show_variable(self, vid, name, y):
        self.monitors.append({"id": vid, "mode": "default", "opcode": "data_variable", "params": {"VARIABLE": name},
                              "spriteName": None, "value": 0, "width": 0, "height": 0, "x": 5, "y": y, "visible": True,
                              "sliderMin": 0, "sliderMax": 100, "isDiscrete": True})

    def validate(self):
        for t in self.targets:
            b = t["blocks"]
            for k, v in b.items():
                for ref in (v["next"], v["parent"]):
                    assert ref is None or ref in b, (t["name"], k, ref)
                for inp in v["inputs"].values():
                    for item in inp[1:]:
                        if isinstance(item, str):
                            assert item in b and b[item]["parent"] == k, (t["name"], k, item)
            for c in t["costumes"] + t["sounds"]:
                assert c["md5ext"] in self.files

    def save(self, path):
        self.validate()
        proj = {"targets": self.targets, "monitors": self.monitors, "extensions": [],
                "meta": {"semver": "3.0.0", "vm": "0.2.0", "agent": ""}}
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("project.json", json.dumps(proj, ensure_ascii=False))
            for fn, d in self.files.items():
                z.writestr(fn, d)
        return path

    def save_sprite(self, name, path):
        """把專案裡的某個角色另存成 .sprite3（給學生「上傳角色」用）。"""
        t = next(t for t in self.targets if t["name"] == name)
        meta = {k: v for k, v in t.items() if k != "layerOrder"}
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("sprite.json", json.dumps(meta, ensure_ascii=False))
            for c in t["costumes"] + t["sounds"]:
                z.writestr(c["md5ext"], self.files[c["md5ext"]])
        return path


def describe(path):
    """印出 sb3 裡每個角色的造型、音效與程式（讀使用者上傳的專案時先用這個）。"""
    z = zipfile.ZipFile(path)
    p = json.loads(z.read("project.json"))

    def inp(b, v):
        item = v[1]
        if item is None:
            return "∅"
        if isinstance(item, list):
            return f"({item[1]})" if item[0] == 12 else repr(item[1])
        return expr(b, item)

    def expr(b, bid):
        blk = b[bid]
        parts = [f"{k}={inp(b, v)}" for k, v in blk["inputs"].items() if k not in ("SUBSTACK", "SUBSTACK2")]
        parts += [f"{k}:{v[0]}" for k, v in blk["fields"].items()]
        return f"{blk['opcode']}({', '.join(parts)})"

    def stack(b, bid, ind):
        while bid:
            blk = b[bid]
            print("  " * ind + expr(b, bid))
            for k in ("SUBSTACK", "SUBSTACK2"):
                if blk["inputs"].get(k) and blk["inputs"][k][1]:
                    print("  " * (ind + 1) + f"<{k}>")
                    stack(b, blk["inputs"][k][1], ind + 2)
            bid = blk["next"]

    for t in p["targets"]:
        print("=====", t["name"], "| 變數", t["variables"], "| 廣播", t["broadcasts"])
        print("  造型", [(c["name"], c["rotationCenterX"], c["rotationCenterY"]) for c in t["costumes"]])
        print("  音效", [s["name"] for s in t["sounds"]])
        for bid, blk in t["blocks"].items():
            if isinstance(blk, dict) and blk.get("topLevel"):
                print("  --- 程式")
                stack(t["blocks"], bid, 2)


if __name__ == "__main__":
    import sys
    describe(sys.argv[1])
