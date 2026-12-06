"""把一課寫成 Scratch 探索室網站的格式（lessons/<課程id>/）。

一課需要：course.json、lesson-data.js、scripts.json、content.json、tutorial.html、game.html、project.sb3、assets/
scripts.json 用 scratchblocks 繁中語法，字串以 vendor/zh-tw.json 為準，例如：
  當 @greenFlag 被點擊 / 當分身產生 / 分身刪除 / 停止 [這個物件的其它程式 v] / 圖層移到 [最上 v] 層
  <[空白 v] 鍵被按下？> / <碰到 [敵人 v]？> / (生命 :: variables) / 定位到 [小鳥 v] 位置 / 結束
"""
import json, os, shutil

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _shell(view, title, other_href, other_label):
    return ('<!doctype html>\n<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{title}</title><link rel="stylesheet" href="../../shared/site.css"></head>\n'
            f'<body data-view="{view}" data-course="./course.json"><header><a class="brand" href="../../">✦ Scratch 探索室</a>'
            f'<nav><a href="../../">課程首頁</a><a href="{other_href}">{other_label}</a></nav></header>'
            '<main id="app"><p role="status">正在載入課程…</p></main><footer>Scratch 探索室 · '
            '<a href="../../third-party.html">程式庫來源與授權</a></footer>'
            '<script type="module" src="../../shared/entry.js"></script></body></html>')


LESSON_CODE_FN = ("export function lessonCode(l,scripts,marked=false){if(l.script===undefined)return '';"
                  "const source=scripts[l.script].code.split('\\n');return l.lines.map(i=>(l.overrides?.[i]||source[i])"
                  "+(marked&&l.added.includes(i)&&source[i]!=='結束'?' // ★ 新增':'')).join('\\n');}")


class Lesson:
    """scripts: [(角色, 標籤, 程式碼)]，用 add_script 依序加入，回傳編號。"""

    def __init__(self, course_id, repo=REPO):
        self.id, self.repo = course_id, repo
        self.dir = os.path.join(repo, "lessons", course_id)
        self.scripts, self.steps = [], []

    def add_script(self, target, label, code):
        self.scripts.append((target, label, code.strip("\n")))
        return len(self.scripts) - 1

    def nlines(self, script):
        return len(self.scripts[script][2].split("\n"))

    def full(self, script):
        return list(range(self.nlines(script)))

    def step(self, sid, stage, title, target, actions, check, script=None, lines=None, added=None, **kw):
        """kind="prepare"/"checkpoint"；可加 back、explanation={"points":[...]}、diagram、extra、material。"""
        d = {"id": sid, "stage": stage, "title": title, "target": target, "actions": actions, "check": check}
        if script is not None:
            lines = self.full(script) if lines is None else lines
            added = lines if added is None else added
            assert all(0 <= i < self.nlines(script) for i in lines) and set(added) <= set(lines), sid
            d.update(script=script, lines=lines, requiresBlocks=True, added=added)
        d.update(kw)
        self.steps.append(d)
        return d

    def write(self, course, stages, meta, content, assets, project_sb3):
        """course: course.json 內容（scriptLabels 會自動填）；assets: {檔名: bytes 或 檔案路徑}"""
        os.makedirs(os.path.join(self.dir, "assets"), exist_ok=True)
        course = dict(course, id=self.id, scriptLabels=[lab for _, lab, _ in self.scripts])
        for k, v in {"project": "project.sb3", "lessonData": "lesson-data.js", "scripts": "scripts.json",
                     "content": "content.json", "game": "game.html", "tutorial": "tutorial.html"}.items():
            course.setdefault(k, v)
        json.dump(course, open(os.path.join(self.dir, "course.json"), "w"), ensure_ascii=False, indent=2)
        json.dump([{"target": t, "code": c} for t, _, c in self.scripts], open(os.path.join(self.dir, "scripts.json"), "w"),
                  ensure_ascii=False, indent=2)
        json.dump(content, open(os.path.join(self.dir, "content.json"), "w"), ensure_ascii=False, indent=2)
        with open(os.path.join(self.dir, "lesson-data.js"), "w") as f:
            f.write("export const stages=" + json.dumps(stages, ensure_ascii=False) + ";\n")
            f.write("export const tutorialMeta=" + json.dumps(meta, ensure_ascii=False, indent=2) + ";\n")
            f.write("export const lessons=" + json.dumps(self.steps, ensure_ascii=False, indent=2) + ";\n")
            f.write(LESSON_CODE_FN + "\n")
        t = course["title"]
        open(os.path.join(self.dir, "tutorial.html"), "w").write(_shell("tutorial", f"{t}｜Scratch 逐步教學", "game.html", "開始遊戲 ↗"))
        open(os.path.join(self.dir, "game.html"), "w").write(_shell("game", f"{t}｜開始遊戲", "tutorial.html", "Scratch 教學 ↗"))
        for name, src in assets.items():
            dst = os.path.join(self.dir, "assets", name)
            if isinstance(src, (bytes, bytearray)):
                open(dst, "wb").write(src)
            else:
                shutil.copy(src, dst)
        shutil.copy(project_sb3, os.path.join(self.dir, "project.sb3"))
        register(self.id, self.repo)


def register(course_id, repo=REPO):
    """把課程加進 courses.json（保留原本的 CRLF 換行，GitHub 上的差異最小）。"""
    path = os.path.join(repo, "courses.json")
    raw = open(path, newline="").read()
    crlf = "\r\n" in raw
    reg = json.loads(raw)
    if any(c["id"] == course_id for c in reg["courses"]):
        return
    reg["courses"].append({"id": course_id, "config": f"lessons/{course_id}/course.json",
                           "game": f"lessons/{course_id}/game.html", "tutorial": f"lessons/{course_id}/tutorial.html"})
    text = json.dumps(reg, ensure_ascii=False, indent=2) + "\n"
    open(path, "w", newline="").write(text.replace("\n", "\r\n") if crlf else text)
