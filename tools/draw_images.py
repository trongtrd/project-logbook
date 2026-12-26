"""Draw the pictures in the README. Run: python tools/draw_images.py

It writes docs/images/*.svg: each picture in English and Vietnamese, for light and dark pages,
and for wide and narrow screens, and the picture that GitHub shows when somebody shares a link.
GitHub wants that one as a PNG: open social-preview.svg in a browser and save it with 1280 x 640 pixels.
The script needs Python 3.10 or later and nothing else.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs/images"
SANS = "-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
THEMES = {
    "light": dict(paper="#ffffff", card="#ffffff", ink="#1f2937", muted="#57606a", line="#d0d7de", edge="#afb8c1", band="#fdf4ef", accent="#bf4520", arrow="#7a8494"),
    "dark": dict(paper="#0d1117", card="#161b22", ink="#e6edf3", muted="#9aa4b2", line="#3d444d", edge="#57606a", band="#2b1b14", accent="#f0885e", arrow="#8b949e"),
}

STORY = {
    "en": dict(
        title="One project, one week, two AI apps",
        lead="Every chat ends. The project folder carries the work to the next one.",
        desc="On Monday Claude sets up the project folder. On Wednesday a session is cut off and its note stays open. On Thursday you edit the report in Word. On Friday Codex finds both in the folder, asks, keeps your edit and saves the finished section as a new version.",
        lanes=(["You"], ["AI agent"], ["Project", "folder"]), lane_note=["a new chat", "each time"],
        links=("writes", "cut off", "you save", "reads", "writes"),
        foot="Invented example: a survey of library visitors.",
        days=[
            ("MON", "Set up", "Claude", ["“project-logbook setup”", "Answer the questions,", "then say yes."],
             ["Asks about the project,", "proposes folders and", "rules, and writes them", "only after your yes."],
             [("AGENTS.md", ["goal, folders, rules"]), ("STATUS.md", ["next step: section 2"])]),
            ("WED", "Session cut off", "Claude", ["“Write section 2 of", "the report.”"],
             ["Opens a session note", "and starts section 2.", "The app closes in the", "middle of a sentence."],
             [("session note", ["Status: open"]), ("report_v2.docx", ["half a section"])]),
            ("THU", "Work outside a chat", "Word", ["Correct section 1 in", "Word and save. No AI", "app is open."],
             [],
             [("report_v2.docx", ["newer than the last", "session note"])]),
            ("FRI", "Pick up the work", "Codex", ["“Finish section 2 of", "the report.”"],
             ["Runs the check, finds the", "open note and your edit.", "Asks if that session still", "runs, keeps the edit and", "finishes section 2."],
             [("report_v3.docx", ["section 2 finished,", "your edit kept"]), ("STATUS.md", ["next step: section 3"])]),
        ]),
    "vi": dict(
        title="Một dự án, một tuần, hai ứng dụng AI",
        lead="Cuộc trò chuyện nào rồi cũng kết thúc. Nhờ thư mục dự án, phiên sau vẫn làm tiếp được.",
        desc="Thứ Hai, Claude thiết lập thư mục dự án. Thứ Tư, một phiên bị ngắt giữa chừng và ghi chép phiên vẫn chưa đóng. Thứ Năm, bạn sửa báo cáo trong Word. Thứ Sáu, Codex nhận ra cả hai việc từ thư mục, hỏi lại, giữ phần bạn sửa và lưu mục 2 đã xong thành bản mới.",
        lanes=(["Bạn"], ["AI agent"], ["Thư mục", "dự án"]), lane_note=["mỗi lần một", "phiên mới"],
        links=("ghi", "bị ngắt", "bạn lưu", "đọc", "ghi"),
        foot="Ví dụ giả định: khảo sát người dùng thư viện.",
        days=[
            ("THỨ HAI", "Thiết lập", "Claude", ["“project-logbook setup”", "Trả lời câu hỏi, rồi", "nói đồng ý."],
             ["Hỏi về dự án, đề xuất", "thư mục và quy tắc, chỉ", "ghi file sau khi bạn", "đồng ý."],
             [("AGENTS.md", ["mục tiêu, thư mục, quy tắc"]), ("STATUS.md", ["bước tiếp theo: mục 2"])]),
            ("THỨ TƯ", "Phiên bị ngắt", "Claude", ["“Viết mục 2 của", "báo cáo.”"],
             ["Tạo ghi chép phiên và", "bắt đầu viết mục 2.", "Ứng dụng tắt khi đang", "viết dở một câu."],
             [("ghi chép phiên", ["Status: open"]), ("report_v2.docx", ["mới viết được nửa mục"])]),
            ("THỨ NĂM", "Làm ngoài phiên", "Word", ["Sửa mục 1 trong Word", "rồi lưu. Không mở ứng", "dụng AI nào."],
             [],
             [("report_v2.docx", ["mới hơn ghi chép phiên", "gần nhất"])]),
            ("THỨ SÁU", "Làm tiếp", "Codex", ["“Viết nốt mục 2 của", "báo cáo.”"],
             ["Chạy kiểm tra, thấy ghi", "chép chưa đóng và phần", "bạn sửa. Hỏi phiên kia", "còn chạy không, giữ phần", "sửa rồi viết nốt mục 2."],
             [("report_v3.docx", ["mục 2 đã xong, giữ", "phần bạn sửa"]), ("STATUS.md", ["bước tiếp theo: mục 3"])]),
        ]),
}

SESSION = {
    "en": dict(
        title="How one session runs", desc="A session opens by running the check and reading three short records, works with a session note that is updated after each result, and closes by rewriting the status. The next session starts from those records.",
        steps=[
            ("1  Open", [["Run check.py: was a session cut", "off, did a file change meanwhile?"], ["Read STATUS.md, DECISIONS.md", "and the last session note."], ["Say where the work stands."]]),
            ("2  Work", [["Open a session note before the", "first change to a file."], ["Update the note and STATUS.md", "after each finished result."], ["Save a new version as a new file."]]),
            ("3  Close", [["Write what was done, what was", "not checked and what comes next."], ["Rewrite STATUS.md so that it is", "true now."], ["Set the note to closed."]]),
        ],
        back="The next session starts again at 1, in any app, from the files alone"),
    "vi": dict(
        title="Một phiên làm việc diễn ra thế nào", desc="Mở phiên bằng cách chạy kiểm tra và đọc ba file ghi chép ngắn, làm việc với một ghi chép phiên được cập nhật mỗi khi xong một phần việc, và đóng phiên bằng cách viết lại hiện trạng. Phiên sau bắt đầu từ các file đó.",
        steps=[
            ("1  Mở phiên", [["Chạy check.py: có phiên nào bị", "ngắt, có file nào đã thay đổi?"], ["Đọc STATUS.md, DECISIONS.md", "và ghi chép phiên gần nhất."], ["Báo công việc đã đến đâu."]]),
            ("2  Làm việc", [["Tạo ghi chép phiên trước khi", "sửa file đầu tiên."], ["Cập nhật ghi chép và STATUS.md", "mỗi khi xong một phần việc."], ["Lưu bản mới thành file mới."]]),
            ("3  Đóng phiên", [["Ghi việc đã làm, việc chưa kiểm", "tra và bước tiếp theo."], ["Viết lại STATUS.md cho đúng", "hiện trạng."], ["Chuyển ghi chép sang closed."]]),
        ],
        back="Phiên sau bắt đầu lại từ bước 1, ở ứng dụng nào cũng được, chỉ cần các file này"),
}


class Drawing:
    def __init__(self, name, theme, width, height, title, desc):
        self.colour, self.name, self.width, self.parts = THEMES[theme], name, width, []
        self.height(height)
        self.add('<title id="%s-title">%s</title><desc id="%s-desc">%s</desc><defs>' % (name, escape(title), name, escape(desc)))
        for colour in ("arrow", "accent"):
            self.add('<marker id="%s" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0.5 L7.5,4 L0,7.5 Z" fill="%s"/></marker>' % (colour, self.colour[colour]))
        self.add('</defs>')
        self.add('<rect width="100%%" height="100%%" fill="%s"/>' % self.colour["paper"])

    def height(self, height):
        """The tall pictures find out how high they are only at the end."""
        size = (self.width, height)
        self.head = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-labelledby="%s-title %s-desc">' % (size + size + (self.name, self.name))

    def add(self, text):
        self.parts.append(text)

    def box(self, x, y, w, h, fill="card", stroke="edge", radius=6):
        edge = ' stroke="%s"' % self.colour[stroke] if stroke else ""
        self.add('<rect x="%g" y="%g" width="%g" height="%g" rx="%d" fill="%s"%s/>' % (x, y, w, h, radius, self.colour[fill], edge))

    def text(self, x, y, rows, size=13, fill="ink", weight=400, mono=False, anchor="start", step=18):
        for number, row in enumerate([rows] if isinstance(rows, str) else rows):
            self.add('<text x="%g" y="%g" font-family="%s" font-size="%g" font-weight="%d" fill="%s" text-anchor="%s">%s</text>' % (x, y + number * step, MONO if mono else SANS, size, weight, self.colour[fill], anchor, escape(row)))

    def path(self, d, colour="arrow", dashed=False, arrow=True):
        self.add('<path d="%s" fill="none" stroke="%s" stroke-width="1.5"%s%s/>' % (d, self.colour[colour], ' stroke-dasharray="5,4"' if dashed else "", ' marker-end="url(#%s)"' % colour if arrow else ""))

    def records(self, x, y, records, size=14.5, step=19):
        for name, rows in records:
            self.text(x, y, name, size, weight=600, mono="." in name)
            self.text(x, y + step + 1, rows, size, "muted", step=step)
            y += step * (len(rows) + 1) + 13

    def steps(self, x, y, steps, size, step):
        """Short points, each with a dot in front of its first line."""
        for rows in steps:
            self.add('<circle cx="%g" cy="%g" r="2" fill="%s"/>' % (x + 2, y - size * 0.34, self.colour["muted"]))
            self.text(x + 13, y, rows, size, step=step)
            y += step * len(rows) + 5

    def save(self, name):
        (OUT / (name + ".svg")).write_text("\n".join([self.head] + self.parts + ["</svg>", ""]), encoding="utf-8", newline="\n")


def wrap(rows, limit):
    """Join rows that were broken for the wide picture and break them again at another length."""
    lines = [""]
    for word in " ".join(rows).split():
        if lines[-1] and len(lines[-1]) + len(word) + 1 > limit:
            lines.append(word)
        else:
            lines[-1] = (lines[-1] + " " + word).strip()
    return lines


def story_wide(language, theme):
    s, columns, width = STORY[language], (136, 344, 552, 760), 196
    d = Drawing("story", theme, 984, 640, s["title"], s["desc"])
    d.text(28, 42, s["title"], 23, weight=650)
    d.text(28, 67, s["lead"], 15.5, "muted")
    d.path("M28,144 H956", "line", arrow=False)
    for y, lane in zip((207, 322, 470), s["lanes"]):
        d.text(28, y, lane, 15.5, weight=650, step=20)
    d.text(28, 342, s["lane_note"], 14, "muted", step=18)
    a, b, c, e = columns
    for x in (a, b, e):
        d.path("M%d,244 V274" % (x + 98))
    d.path("M%d,398 V430" % (a + 98))
    d.path("M%d,398 V430" % (b + 98), dashed=True)
    d.path("M%d,244 V430" % (c + 98))
    d.path("M%d,432 V400" % (e + 40), "accent")
    d.path("M%d,398 V430" % (e + 126))
    for x, word in zip((a + 108, b + 108, c + 108, e + 50, e + 136), s["links"]):
        reads = x == e + 50
        d.text(x, 420, word, 14, "accent" if reads else "muted", 600 if reads else 400)
    d.box(a - 12, 432, e + width - a + 24, 166, "band", "accent", 8)
    for x, (day, name, app, you, agent, folder) in zip(columns, s["days"]):
        d.text(x, 104, "%s · %s" % (day, app), 13.5, "muted", 600)
        d.text(x, 128, name, 17.5, weight=650)
        d.box(x, 160, width, 84)
        d.text(x + 14, 207 - 10 * (len(you) - 1), you, 15, step=20)
        if agent:
            d.box(x, 276, width, 122)
            d.text(x + 14, 342 - 10 * (len(agent) - 1), agent, 15, step=20)
        if x != a:
            d.path("M%d,448 V582" % (x - 6), "line", arrow=False)
        d.records(x + 8, 462, folder)
    d.text(28, 624, s["foot"], 14, "muted")
    return d


def story_narrow(language, theme):
    s, column = STORY[language], 94
    d = Drawing("story", theme, 340, 0, s["title"], s["desc"])
    lead = wrap([s["lead"]], 44)
    d.text(0, 22, s["title"], 17, weight=650)
    d.text(0, 45, lead, 14, "muted")
    y = 52 + 18 * len(lead)
    for day, name, app, you, agent, folder in s["days"]:
        d.path("M0,%d H340" % y, "line", arrow=False)
        d.text(0, y + 26, name, 16, weight=650)
        d.text(340, y + 26, "%s · %s" % (day, app), 13, "muted", 600, anchor="end")
        y += 40
        for lane, rows in ((0, you), (1, agent)):
            if rows:
                rows = wrap(rows, 33)
                height = 19 * len(rows) + 13
                d.box(0.75, y, 338.5, height)
                d.text(12, y + 21, s["lanes"][lane], 13.5, "muted", 600)
                d.text(column, y + 21, rows, 14, step=19)
                y += height + 6
        folder = [(record, wrap(rows, 35)) for record, rows in folder]
        height = sum(18 * (len(rows) + 1) + 13 for _, rows in folder) + 4
        d.box(0.75, y, 338.5, height, "band", "accent")
        d.text(12, y + 22, s["lanes"][2], 13.5, "accent", 600)
        d.records(column, y + 22, folder, 14, 18)
        y += height + 16
    d.text(0, y + 6, s["foot"], 13, "muted")
    d.height(y + 16)
    return d


def session_wide(language, theme):
    s = SESSION[language]
    d = Drawing("session", theme, 984, 262, s["title"], s["desc"])
    for number, (name, rows) in enumerate(s["steps"]):
        x = 28 + number * 320
        d.box(x, 24, 288, 172)
        d.text(x + 18, 55, name, 17.5, "accent" if number == 0 else "ink", 650)
        d.steps(x + 18, 84, rows, 15, 20)
        if number:
            d.path("M%d,110 H%d" % (x - 32, x - 3))
    d.path("M812,196 V216 Q812,224 804,224 H180 Q172,224 172,216 V200", "accent")
    d.text(492, 249, s["back"], 15, "accent", 600, anchor="middle")
    return d


def session_narrow(language, theme):
    s, y = SESSION[language], 1
    d = Drawing("session", theme, 340, 0, s["title"], s["desc"])
    for number, (name, rows) in enumerate(s["steps"]):
        if number:
            d.path("M170,%d V%d" % (y - 26, y - 3))
        rows = [wrap(row, 38) for row in rows]
        height = 52 + sum(19 * len(row) + 5 for row in rows)
        d.box(0.75, y, 338.5, height)
        d.text(14, y + 28, name, 16.5, "accent" if number == 0 else "ink", 650)
        d.steps(14, y + 54, rows, 14, 19)
        y += height + 26
    d.text(170, y, wrap([s["back"]], 42), 14, "accent", 600, anchor="middle", step=19)
    d.height(y + 19 * len(wrap([s["back"]], 42)) - 6)
    return d


def social():
    d = Drawing("social", "light", 1280, 640, "Project Logbook", "An agent skill for Claude Code and Codex. The next chat finds in your project folder what comes next, what was decided and what was cut off.")
    d.text(80, 142, "Project Logbook", 92, weight=700)
    d.text(84, 226, "Close the chat. Keep the project.", 44, "muted")
    d.text(84, 292, "An agent skill for Claude Code and Codex", 32, weight=600)
    d.box(60, 352, 1160, 226, "band", "accent", 14)
    d.text(96, 408, "What the next chat finds in your project folder", 28, "accent", 600)
    for x, what, file in ((96, "What comes next", "STATUS.md"), (468, "What was decided", "DECISIONS.md"), (840, "What was cut off", "sessions/")):
        d.text(x, 478, what, 34, weight=650)
        d.text(x, 520, file, 27, "muted", mono=True)
    return d


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for picture, shapes in (("story", (story_wide, story_narrow)), ("session", (session_wide, session_narrow))):
        for language in ("en", "vi"):
            for theme in THEMES:
                for shape, draw in zip(("wide", "narrow"), shapes):
                    draw(language, theme).save("-".join((picture, language, shape, theme)))
    social().save("social-preview")
    print("Wrote %d pictures to %s" % (len(list(OUT.glob("*.svg"))), OUT.name))
