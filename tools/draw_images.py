"""Generate the English and Vietnamese README diagrams, Python 3.10+.

Run python tools/draw_images.py. Add --png on Windows with Pillow and
Segoe UI to refresh the 1280 x 640 social preview from the same drawing.
"""
import argparse
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "docs/images"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"

THEMES = {
    "light": {
        "paper": "#ffffff",
        "surface": "#f6f8fa",
        "card": "#ffffff",
        "ink": "#1f2937",
        "muted": "#4b5563",
        "soft": "#6b7280",
        "edge": "#cbd5e1",
        "rule": "#e2e8f0",
        "focal_bg": "#fff4ed",
        "accent": "#a73a19",
        "connector": "#64748b",
        "ok": "#166534",
        "ok_bg": "#f0fdf4",
        "ok_edge": "#86efac",
    },
    "dark": {
        "paper": "#0d1117",
        "surface": "#161b22",
        "card": "#0d1117",
        "ink": "#edf2f7",
        "muted": "#b4bec9",
        "soft": "#8b949e",
        "edge": "#30363d",
        "rule": "#21262d",
        "focal_bg": "#2b1b14",
        "accent": "#ff996e",
        "connector": "#8b949e",
        "ok": "#86efac",
        "ok_bg": "#0f2419",
        "ok_edge": "#238636",
    },
}

STORY_COPY = {
    "en": {
        "title": "Close one chat. Continue in another.",
        "subtitle": "Shared folder continuity  ·  Claude · Codex · Antigravity",
        "desc": (
            "Session 1 in Claude pauses or hits a usage limit with its session note still open. "
            "Between chats you edit the draft directly in Word, Excel, or Stata. "
            "A fresh session in Codex or Antigravity reads your shared project folder, spots both "
            "the open note and your manual edit, asks you to confirm, and saves v3 with your edit kept."
        ),
        "s1_tag": "SESSION 1 · CLAUDE",
        "s1_head": "Chat pauses or hits limit",
        "s1_body": "Usage cap reached, or chat\nstops mid-draft. The note\nstays marked open.",
        "s1_body_narrow": "Usage cap reached, or chat stops\nmid-draft. Note stays open.",
        "s1_foot": "Status: open",
        "folder_tag": "YOUR PROJECT FOLDER",
        "folder_head": "Memory stays in your folder",
        "folder_items": [
            ("Rules", "AGENTS.md"),
            ("Progress", "STATUS.md"),
            ("Decisions", "DECISIONS.md"),
            ("Notes", "sessions/"),
        ],
        "human_tag": "BETWEEN CHATS · NO AI OPEN",
        "human_head": "You edit directly in Word or Excel",
        "human_foot": "Saved straight into your folder",
        "s2_tag": "NEW CHAT · CODEX / ANTIGRAVITY",
        "s2_head": "Reads folder & checks first",
        "s2_body": "Spots the open note and\nyour newer manual edit.",
        "gate_tag": "YOU DECIDE",
        "gate_body": "Did Session 1 stop? Confirm\nbefore I keep your edit in v3.",
        "s2_foot": "Edit kept · v3 saved",
        "why_head": "Why continuity holds",
        "why_body": "Chats reset and tools change.\nYour folder keeps the rules,\ndecisions, and latest state.",
        "lbl_writes": "WRITES",
        "lbl_save": "YOU SAVE",
        "lbl_reads": "READS",
    },
    "vi": {
        "title": "Đóng khung chat, giữ trọn mạch dự án",
        "subtitle": "Hồ sơ chung tại thư mục · Claude · Codex · Antigravity",
        "desc": (
            "Phiên 1 trên Claude hết lượt dùng hoặc bị ngắt khi nhật ký phiên vẫn mở. "
            "Giữa hai phiên, bạn tự sửa tài liệu trong Word, Excel hoặc Stata. "
            "Phiên mới trên Codex hoặc Antigravity đọc thư mục dự án, phát hiện phiên chưa đóng "
            "và phần bạn tự sửa, hỏi bạn xác nhận rồi lưu bản v3 giữ nguyên phần bạn sửa."
        ),
        "s1_tag": "PHIÊN 1 · CLAUDE",
        "s1_head": "Hết lượt hoặc ngắt phiên",
        "s1_body": "Hết hạn mức gói dùng hoặc\nchat dừng giữa chừng. Nhật\nký phiên vẫn ở trạng thái mở.",
        "s1_body_narrow": "Hết hạn mức hoặc chat dừng giữa\nchừng. Nhật ký phiên vẫn mở.",
        "s1_foot": "Status: open",
        "folder_tag": "THƯ MỤC DỰ ÁN CỦA BẠN",
        "folder_head": "Trí nhớ nằm ngay tại thư mục",
        "folder_items": [
            ("Quy tắc", "AGENTS.md"),
            ("Tiến độ", "STATUS.md"),
            ("Quyết định", "DECISIONS.md"),
            ("Nhật ký", "sessions/"),
        ],
        "human_tag": "GIỮA HAI PHIÊN · KHÔNG MỞ AI",
        "human_head": "Bạn tự sửa bằng Word hay Excel",
        "human_foot": "Lưu trực tiếp vào thư mục dự án",
        "s2_tag": "PHIÊN MỚI · CODEX / ANTIGRAVITY",
        "s2_head": "Đọc hồ sơ & rà soát trước",
        "s2_body": "Nhận ra phiên cũ chưa đóng\nvà tệp bạn vừa chỉnh sửa.",
        "gate_tag": "BẠN XÁC NHẬN",
        "gate_body": "Phiên cũ đã dừng chưa? Đồng ý\nđể giữ phần bạn sửa ở bản v3.",
        "s2_foot": "Giữ phần sửa · lưu v3",
        "why_head": "Vì sao không mất mạch?",
        "why_body": "Khung chat đóng, đổi công cụ AI.\nThư mục dự án vẫn giữ đủ quy\ntắc, tiến độ và quyết định cũ.",
        "lbl_writes": "GHI",
        "lbl_save": "BẠN LƯU",
        "lbl_reads": "ĐỌC",
    },
}

SESSION_COPY = {
    "en": {
        "title": "How a project runs across sessions",
        "subtitle": "Set up once  ·  Chat normally every day  ·  Check anytime",
        "desc": (
            "Run project-logbook setup once to agree on folders and rules. Every day, chat normally "
            "without invoking the skill: agents open and check for outside edits or cut-off chats, "
            "log work before editing, and close with updated next steps so the next chat in Claude, "
            "Codex, or Antigravity resumes cleanly. Run project-logbook check anytime to audit or upgrade rules."
        ),
        "setup_tag": "ONCE  ·  START PROJECT",
        "setup_cmd": "project-logbook setup",
        "setup_body": "Asks up to 2 short rounds.\nProposes folders & rules.\nWaits for your yes first.",
        "setup_body_narrow": "≤2 short question rounds. Proposes folders &\nrules, and waits for your approval first.",
        "check_tag": "ANYTIME  ·  AUDIT / UPGRADE",
        "check_cmd": "project-logbook check",
        "check_body": "Finds contradictions, stale\ntasks, or rule updates.\nAsks before any repair.",
        "check_body_narrow": "Spots contradictions, stale tasks, or rule\nupdates, and asks before any repair.",
        "zone_tag": "EVERYDAY WORK  —  JUST CHAT NORMALLY (NO SKILL COMMAND NEEDED)",
        "zone_tag_narrow": "EVERYDAY WORK  —  CHAT NORMALLY",
        "entry_pill": "Outside edits  /  cut-off chat",
        "steps": [
            ("01", "Open & check", "Read rules, status &\ndecisions. Spot manual\nedits & open notes.\nAsk if unclear."),
            ("02", "Work & log", "Start a session note\nbefore editing. Keep\nearlier draft versions\nuntouched."),
            ("03", "Close & hand off", "Mark note closed.\nUpdate next step.\nReport what stays\nunchecked."),
        ],
        "steps_narrow": [
            ("01", "Open & check", "Read rules, status & decisions. Spot manual\nedits & open notes; ask if unclear."),
            ("02", "Work & log", "Start a session note before editing. Keep\nearlier draft versions untouched."),
            ("03", "Close & hand off", "Mark note closed, update the next step,\nand report what remains unchecked."),
        ],
        "loop_label": "NEXT CHAT (CLAUDE, CODEX, OR ANTIGRAVITY) STARTS HERE",
        "loop_narrow": "Next chat (same or other app) restarts at 01",
    },
    "vi": {
        "title": "Cách một dự án vận hành qua nhiều phiên",
        "subtitle": "Thiết lập 1 lần  ·  Chat tự nhiên hằng ngày  ·  Rà soát bất cứ lúc nào",
        "desc": (
            "Chạy project-logbook setup một lần để chốt thư mục và quy tắc. Hằng ngày, bạn chỉ cần "
            "trao đổi bình thường mà không cần gọi skill: AI tự mở và rà soát tệp bạn tự sửa hoặc phiên bị ngắt, "
            "ghi nhật ký trước khi chỉnh sửa, rồi đóng phiên và cập nhật bước tiếp theo để phiên sau trên "
            "Claude, Codex hay Antigravity tiếp nối ngay. Dùng project-logbook check bất cứ khi nào cần rà soát."
        ),
        "setup_tag": "MỘT LẦN  ·  KHỞI TẠO",
        "setup_cmd": "project-logbook setup",
        "setup_body": "Hỏi tối đa 2 lượt ngắn.\nĐề xuất thư mục & quy tắc.\nChỉ tạo tệp khi bạn đồng ý.",
        "setup_body_narrow": "Hỏi tối đa 2 lượt ngắn. Đề xuất thư mục &\nquy tắc, chỉ tạo tệp khi bạn đồng ý.",
        "check_tag": "BẤT CỨ LÚC NÀO  ·  RÀ SOÁT",
        "check_cmd": "project-logbook check",
        "check_body": "Tìm điểm vênh, việc cũ còn\ntồn hoặc bản cập nhật mới.\nHỏi ý kiến bạn trước khi sửa.",
        "check_body_narrow": "Tìm điểm vênh, việc cũ còn tồn hoặc bản\ncập nhật quy tắc; luôn hỏi trước khi sửa.",
        "zone_tag": "LÀM VIỆC HẰNG NGÀY  —  CHAT BÌNH THƯỜNG (KHÔNG CẦN GỌI SKILL)",
        "zone_tag_narrow": "LÀM VIỆC HẰNG NGÀY  —  CHAT TỰ NHIÊN",
        "entry_pill": "Tệp bạn tự sửa  /  phiên bị ngắt",
        "steps": [
            ("01", "Mở & rà soát", "Đọc quy tắc, tiến độ &\nquyết định. Kiểm tra tệp\ntự sửa & phiên còn mở.\nHỏi lại nếu chưa rõ."),
            ("02", "Làm & ghi chép", "Mở nhật ký phiên trước\nkhi sửa tệp. Lưu bản\nthảo mới, không ghi đè\nbản cũ."),
            ("03", "Đóng & bàn giao", "Đóng nhật ký phiên.\nCập nhật bước tiếp theo.\nNêu rõ những phần\nchưa kiểm tra."),
        ],
        "steps_narrow": [
            ("01", "Mở & rà soát", "Đọc quy tắc, tiến độ & quyết định. Kiểm tra\ntệp tự sửa & phiên mở; hỏi lại nếu chưa rõ."),
            ("02", "Làm & ghi chép", "Mở nhật ký phiên trước khi sửa tệp. Lưu\nbản thảo mới, không ghi đè bản cũ."),
            ("03", "Đóng & bàn giao", "Đóng nhật ký phiên, cập nhật bước tiếp theo\nvà nêu rõ những phần chưa kiểm tra."),
        ],
        "loop_label": "PHIÊN MỚI (CLAUDE, CODEX HOẶC ANTIGRAVITY) BẮT ĐẦU TẠI ĐÂY",
        "loop_narrow": "Phiên mới (cùng hoặc khác app AI) quay lại bước 01",
    },
}


class Drawing:
    def __init__(self, width, height, theme, slug, title, desc):
        self.size = width, height
        self.colors = THEMES[theme]
        self.slug = slug
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" '
            f'aria-labelledby="{slug}-title {slug}-desc">',
            f'<title id="{slug}-title">{escape(title)}</title>',
            f'<desc id="{slug}-desc">{escape(desc)}</desc>',
            "<defs>",
            self._marker(f"{slug}-arr", self.colors["connector"]),
            self._marker(f"{slug}-arr-acc", self.colors["accent"]),
            "</defs>",
        ]
        self.shapes = []
        self.box(0, 0, width, height, "paper", radius=0)

    @staticmethod
    def _marker(marker_id, color):
        return (
            f'<marker id="{marker_id}" viewBox="0 0 10 10" refX="8.5" refY="5" '
            f'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M 1 1.5 L 8.5 5 L 1 8.5 z" fill="{color}"/></marker>'
        )

    def raw(self, snippet):
        self.parts.append(snippet)

    def box(self, x, y, w, h, fill, radius=8, edge=None, stroke_width=1, dash=None):
        color = self.colors[fill]
        border = self.colors.get(edge) if edge else None
        extra = ""
        if border:
            extra += f' stroke="{border}" stroke-width="{stroke_width}"'
        else:
            extra += ' stroke="none"'
        if dash:
            extra += f' stroke-dasharray="{dash}"'
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"{extra}/>'
        )
        self.shapes.append(("box", (x, y, x + w, y + h), radius, color, border))

    def folder_card(self, x, y, w, h, tab_w=112, tab_h=14, fill="focal_bg", edge="accent", stroke_width=1.5):
        color = self.colors[fill]
        border = self.colors[edge]
        r = 8
        d = (
            f"M {x + r} {y} "
            f"L {x + tab_w - 8} {y} "
            f"Q {x + tab_w} {y} {x + tab_w + 6} {y + 6} "
            f"L {x + tab_w + 14} {y + tab_h} "
            f"L {x + w - r} {y + tab_h} "
            f"Q {x + w} {y + tab_h} {x + w} {y + tab_h + r} "
            f"L {x + w} {y + h - r} "
            f"Q {x + w} {y + h} {x + w - r} {y + h} "
            f"L {x + r} {y + h} "
            f"Q {x} {y + h} {x} {y + h - r} "
            f"L {x} {y + r} "
            f"Q {x} {y} {x + r} {y} Z"
        )
        self.parts.append(
            f'<path d="{d}" fill="{color}" stroke="{border}" stroke-width="{stroke_width}"/>'
        )

    def line(self, x1, y1, x2, y2, color="rule", stroke_width=1, dash=None):
        stroke = self.colors[color]
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{stroke_width}"{extra}/>'
        )

    def path(self, d, color="connector", stroke_width=1.75, dash=None, arrow_end=False):
        stroke = self.colors[color]
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        if arrow_end:
            mid = f"{self.slug}-arr-acc" if color == "accent" else f"{self.slug}-arr"
            extra += f' marker-end="url(#{mid})"'
        self.parts.append(
            f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{stroke_width}" '
            f'stroke-linecap="round" stroke-linejoin="round"{extra}/>'
        )

    def masked_label(self, cx, cy, label, color="muted", bg="paper", size=11, pad_x=6, pad_y=4):
        est_w = max(44, int(len(label) * (size * 0.64)) + pad_x * 2)
        h = size + pad_y * 2
        self.box(cx - est_w // 2, cy - h // 2, est_w, h, bg, radius=3)
        self.text(cx, cy + size // 2 - 2, label, size, color=color, bold=True, mono=True, anchor="middle")

    def text(self, x, y, text, size, color="ink", bold=False, mono=False, anchor=None, line_gap=6):
        fill = self.colors[color]
        family = MONO if mono else SANS
        weight = 700 if bold else 400
        anchor_attr = f' text-anchor="{anchor}"' if anchor else ""
        for line in text.splitlines():
            self.parts.append(
                f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" '
                f'font-weight="{weight}" fill="{fill}"{anchor_attr}>{escape(line)}</text>'
            )
            self.shapes.append(("text", (x, y), line, size, fill, bold))
            y += size + line_gap

    def icon_chat_pause(self, x, y, color="soft"):
        c = self.colors[color]
        self.raw(
            f'<g aria-hidden="true" transform="translate({x},{y})" fill="none" stroke="{c}" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
            f'<rect x="0" y="0" width="22" height="16" rx="4"/>'
            f'<path d="M 6 16 L 4 21 L 11 16"/>'
            f'<line x1="9" y1="5" x2="9" y2="11"/>'
            f'<line x1="13" y1="5" x2="13" y2="11"/>'
            f"</g>"
        )

    def icon_doc_edit(self, x, y, color="muted"):
        c = self.colors[color]
        self.raw(
            f'<g aria-hidden="true" transform="translate({x},{y})" fill="none" stroke="{c}" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M 2 2 L 13 2 L 18 7 L 18 22 L 2 22 Z"/>'
            f'<path d="M 13 2 L 13 7 L 18 7"/>'
            f'<line x1="6" y1="12" x2="12" y2="12"/>'
            f'<line x1="6" y1="16" x2="10" y2="16"/>'
            f'<path d="M 15 19 L 22 12 L 24 14 L 17 21 L 14 22 Z"/>'
            f"</g>"
        )

    def icon_check_chat(self, x, y, color="accent"):
        c = self.colors[color]
        self.raw(
            f'<g aria-hidden="true" transform="translate({x},{y})" fill="none" stroke="{c}" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
            f'<rect x="0" y="0" width="22" height="16" rx="4"/>'
            f'<path d="M 16 16 L 18 21 L 11 16"/>'
            f'<path d="M 6.5 8.5 L 9.5 11.5 L 15.5 5.5"/>'
            f"</g>"
        )

    def icon_folder(self, x, y, color="accent"):
        c = self.colors[color]
        self.raw(
            f'<g aria-hidden="true" transform="translate({x},{y})" fill="none" stroke="{c}" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M 1 4 Q 1 2 3 2 L 8 2 L 10.5 5 L 19 5 Q 21 5 21 7 L 21 16 Q 21 18 19 18 L 3 18 Q 1 18 1 16 Z"/>'
            f"</g>"
        )

    def svg(self):
        return "\n".join([*self.parts, "</svg>", ""])

    def png(self, path):
        from PIL import Image, ImageDraw, ImageFont

        image = Image.new("RGB", self.size)
        canvas = ImageDraw.Draw(image)
        for kind, position, *args in self.shapes:
            if kind == "box":
                radius, color, border = args
                canvas.rounded_rectangle(position, radius=radius, fill=color, outline=border)
            else:
                line, size, color, bold = args
                font = ImageFont.truetype("segoeuib.ttf" if bold else "segoeui.ttf", size)
                if position[0] + font.getlength(line) > self.size[0]:
                    raise ValueError("Text overflows: " + line)
                canvas.text(position, line, color, font=font, anchor="ls")
        image.save(path)


def story_wide(language, theme):
    c = STORY_COPY[language]
    slug = f"story-{language}-wide-{theme}"
    d = Drawing(960, 432, theme, slug, c["title"], c["desc"])

    # Header
    d.text(16, 34, c["title"], 23, bold=True)
    d.text(944, 33, c["subtitle"], 13, color="soft", anchor="end")
    d.line(16, 52, 944, 52, color="rule")

    # Orthogonal connectors drawn BEFORE boxes
    d.path("M 272 172 L 340 172", color="connector", arrow_end=True)
    d.masked_label(306, 152, c["lbl_writes"], color="soft")

    d.path("M 480 316 L 480 284", color="connector", arrow_end=True)
    d.masked_label(530, 300, c["lbl_save"], color="soft")

    d.path("M 616 172 L 684 172", color="accent", stroke_width=2, arrow_end=True)
    d.masked_label(650, 152, c["lbl_reads"], color="accent")

    # Node 1: Session 1 (Left)
    d.box(16, 80, 256, 188, "surface", radius=8, edge="edge")
    d.text(32, 106, c["s1_tag"], 11, color="soft", bold=True, mono=True)
    d.icon_chat_pause(234, 92, color="soft")
    d.text(32, 134, c["s1_head"], 16, bold=True)
    d.text(32, 160, c["s1_body"], 14, color="muted", line_gap=6)
    d.box(32, 230, 114, 24, "card", radius=4, edge="edge")
    d.text(42, 246, c["s1_foot"], 12, color="muted", bold=True, mono=True)

    # Editorial callout beneath Session 1 (balances composition without adding a node box)
    d.line(20, 316, 20, 408, color="accent", stroke_width=3)
    d.text(34, 332, c["why_head"], 14, bold=True)
    d.text(34, 354, c["why_body"], 13, color="muted", line_gap=6)

    # Node 2 (FOCAL): Your Project Folder (Center)
    d.folder_card(344, 72, 272, 208, tab_w=120, tab_h=14, fill="focal_bg", edge="accent")
    d.icon_folder(360, 96, color="accent")
    d.text(390, 110, c["folder_tag"], 11, color="accent", bold=True, mono=True)
    d.text(360, 138, c["folder_head"], 16, bold=True)

    # 2x2 mini-file tiles inside folder
    for idx, (label, fname) in enumerate(c["folder_items"]):
        col, row = idx % 2, idx // 2
        fx = 360 + col * 124
        fy = 154 + row * 56
        d.box(fx, fy, 116, 46, "card", radius=6, edge="edge")
        d.text(fx + 10, fy + 20, label, 13, bold=True)
        d.text(fx + 10, fy + 38, fname, 11, color="soft", mono=True)

    # Node 3: Between Chats — Human Edit (Bottom Center, dashed)
    d.box(316, 316, 328, 96, "card", radius=8, edge="edge", stroke_width=1.25, dash="5,4")
    d.icon_doc_edit(332, 344, color="muted")
    d.text(368, 340, c["human_tag"], 11, color="soft", bold=True, mono=True)
    d.text(368, 366, c["human_head"], 15, bold=True)
    d.text(368, 390, c["human_foot"], 13, color="muted")

    # Node 4: Fresh Session 2 + Human Decision Gate (Right)
    d.box(688, 80, 256, 332, "surface", radius=8, edge="edge")
    d.text(704, 105, c["s2_tag"], 10, color="soft", bold=True, mono=True)
    d.icon_check_chat(906, 92, color="accent")
    d.text(704, 134, c["s2_head"], 16, bold=True)
    d.text(704, 160, c["s2_body"], 14, color="muted", line_gap=6)

    # Embedded Focal Decision Gate
    d.box(704, 212, 224, 128, "focal_bg", radius=6, edge="accent", stroke_width=1.5)
    d.text(718, 236, c["gate_tag"], 11, color="accent", bold=True, mono=True)
    d.text(718, 264, c["gate_body"], 14, color="ink", line_gap=6)
    d.box(718, 304, 196, 24, "ok_bg", radius=4, edge="ok_edge")
    d.text(728, 320, "✓ " + c["s2_foot"], 12, color="ok", bold=True, mono=True)

    # Subtle bottom pointer inside right card
    d.text(704, 372, "report_v1.docx → v2 → v3", 12, color="soft", mono=True)
    d.text(704, 394, "00_admin/STATUS.md", 12, color="soft", mono=True)

    return d


def story_narrow(language, theme):
    c = STORY_COPY[language]
    slug = f"story-{language}-narrow-{theme}"
    d = Drawing(360, 736, theme, slug, c["title"], c["desc"])

    # Compact Header
    d.text(12, 28, c["title"], 16, bold=True)
    d.text(12, 48, "Claude · Codex · Antigravity", 12, color="soft", mono=True)
    d.line(12, 60, 348, 60, color="rule")

    # Connectors (pure top-to-bottom flow, zero crossings)
    d.path("M 180 198 L 180 226", color="connector", arrow_end=True)
    d.masked_label(232, 212, c["lbl_writes"], color="soft")

    d.path("M 180 314 L 180 342", color="connector", arrow_end=True)
    d.masked_label(236, 328, c["lbl_save"], color="soft")

    d.path("M 180 514 L 180 542", color="accent", stroke_width=2, arrow_end=True)
    d.masked_label(232, 528, c["lbl_reads"], color="accent")

    # 1. Session 1
    d.box(12, 72, 336, 126, "surface", radius=8, edge="edge")
    d.text(26, 94, c["s1_tag"], 11, color="soft", bold=True, mono=True)
    d.icon_chat_pause(312, 82, color="soft")
    d.text(26, 118, c["s1_head"], 16, bold=True)
    d.text(26, 140, c["s1_body_narrow"], 13, color="muted", line_gap=5)
    d.text(26, 184, c["s1_foot"], 12, color="accent", bold=True, mono=True)

    # 2. Between Chats (Human Edit)
    d.box(12, 230, 336, 84, "card", radius=8, edge="edge", stroke_width=1.25, dash="5,4")
    d.icon_doc_edit(26, 258, color="muted")
    d.text(62, 252, c["human_tag"], 10, color="soft", bold=True, mono=True)
    d.text(62, 276, c["human_head"], 14, bold=True)
    d.text(62, 298, c["human_foot"], 13, color="muted")

    # 3. Focal: Your Project Folder
    d.folder_card(12, 342, 336, 172, tab_w=132, tab_h=12, fill="focal_bg", edge="accent")
    d.icon_folder(26, 362, color="accent")
    d.text(54, 376, c["folder_tag"], 11, color="accent", bold=True, mono=True)
    d.text(26, 400, c["folder_head"], 15, bold=True)
    for idx, (label, fname) in enumerate(c["folder_items"]):
        col, row = idx % 2, idx // 2
        fx = 26 + col * 158
        fy = 412 + row * 48
        d.box(fx, fy, 150, 42, "card", radius=5, edge="edge")
        d.text(fx + 10, fy + 18, label, 12, bold=True)
        d.text(fx + 10, fy + 34, fname, 10, color="soft", mono=True)

    # 4. Fresh Session 2 + Decision Gate
    d.box(12, 546, 336, 176, "surface", radius=8, edge="edge")
    d.text(26, 568, c["s2_tag"], 10, color="soft", bold=True, mono=True)
    d.icon_check_chat(312, 556, color="accent")
    d.text(26, 592, c["s2_head"], 16, bold=True)
    d.box(26, 606, 308, 102, "focal_bg", radius=6, edge="accent", stroke_width=1.5)
    d.text(38, 626, c["gate_tag"], 11, color="accent", bold=True, mono=True)
    d.text(38, 648, c["gate_body"], 13, color="ink", line_gap=5)
    d.text(38, 696, "✓ " + c["s2_foot"], 12, color="ok", bold=True, mono=True)

    return d


def session_wide(language, theme):
    c = SESSION_COPY[language]
    slug = f"session-{language}-wide-{theme}"
    d = Drawing(960, 420, theme, slug, c["title"], c["desc"])

    # Header
    d.text(16, 34, c["title"], 23, bold=True)
    d.text(944, 33, c["subtitle"], 13, color="soft", anchor="end")
    d.line(16, 52, 944, 52, color="rule")

    # Main Everyday Work outer container (drawn early so internal arrows sit above it)
    d.box(272, 72, 672, 332, "surface", radius=10, edge="edge")
    d.text(292, 98, c["zone_tag"], 11, color="accent", bold=True, mono=True)

    # Connectors drawn BEFORE inner cards
    # setup -> Everyday Zone
    d.path("M 232 148 L 268 148", color="connector", arrow_end=True)
    # check -> Everyday Zone (dashed)
    d.path("M 232 324 L 268 324", color="connector", dash="5,4", arrow_end=True)
    # entry pill -> Step 1
    d.path("M 392 152 L 392 176", color="connector", dash="4,3", arrow_end=True)
    # Step 1 -> Step 2 -> Step 3
    d.path("M 492 252 L 516 252", color="connector", arrow_end=True)
    d.path("M 716 252 L 740 252", color="connector", arrow_end=True)
    # Return loop arrow: Step 3 bottom -> Step 1 bottom (unbroken rail with caption cleanly below)
    d.path(
        "M 832 324 L 832 350 Q 832 358 824 358 L 400 358 Q 392 358 392 350 L 392 328",
        color="accent",
        stroke_width=2,
        arrow_end=True,
    )
    d.text(612, 384, c["loop_label"], 11, color="accent", bold=True, mono=True, anchor="middle")

    # Left Column: ONCE (setup)
    d.box(16, 80, 216, 140, "card", radius=8, edge="edge")
    d.text(30, 104, c["setup_tag"], 11, color="soft", bold=True, mono=True)
    d.text(30, 130, c["setup_cmd"], 13, color="accent", bold=True, mono=True)
    d.text(30, 156, c["setup_body"], 13, color="muted", line_gap=6)

    # Left Column: ANYTIME (check)
    d.box(16, 256, 216, 140, "card", radius=8, edge="edge", dash="5,4")
    d.text(30, 280, c["check_tag"], 11, color="soft", bold=True, mono=True)
    d.text(30, 306, c["check_cmd"], 13, color="ink", bold=True, mono=True)
    d.text(30, 332, c["check_body"], 13, color="muted", line_gap=6)

    # Entry pill for outside edits / cut-off chats
    d.box(292, 116, 200, 36, "card", radius=6, edge="edge", dash="4,3")
    d.text(392, 139, c["entry_pill"], 12, color="muted", bold=True, anchor="middle")

    # 3 Everyday Steps inside the container
    step_x = [292, 520, 744]
    step_w = [200, 196, 180]
    for i, (num, heading, body) in enumerate(c["steps"]):
        x, w = step_x[i], step_w[i]
        focal = i == 0
        d.box(x, 180, w, 144, "focal_bg" if focal else "card", radius=8,
              edge="accent" if focal else "edge", stroke_width=1.5 if focal else 1)
        d.text(x + 14, 206, num, 13, color="accent" if focal else "soft", bold=True, mono=True)
        d.text(x + 42, 206, heading, 15, bold=True)
        d.text(x + 14, 234, body, 13, color="muted", line_gap=6)

    return d


def session_narrow(language, theme):
    c = SESSION_COPY[language]
    slug = f"session-{language}-narrow-{theme}"
    d = Drawing(360, 748, theme, slug, c["title"], c["desc"])

    # Header
    d.text(12, 28, c["title"], 16, bold=True)
    d.line(12, 42, 348, 42, color="rule")

    # Everyday container (drawn before internal connectors)
    d.box(12, 192, 336, 400, "surface", radius=10, edge="edge")
    d.text(26, 216, c["zone_tag_narrow"], 11, color="accent", bold=True, mono=True)

    # Connectors
    d.path("M 180 164 L 180 188", color="connector", arrow_end=True)
    d.path("M 180 252 L 180 272", color="connector", dash="4,3", arrow_end=True)
    d.path("M 180 354 L 180 372", color="connector", arrow_end=True)
    d.path("M 180 454 L 180 472", color="connector", arrow_end=True)
    d.path("M 180 624 L 180 596", color="connector", dash="5,4", arrow_end=True)

    # 1. ONCE: setup
    d.box(12, 56, 336, 108, "card", radius=8, edge="edge")
    d.text(26, 78, c["setup_tag"], 10, color="soft", bold=True, mono=True)
    d.text(26, 100, c["setup_cmd"], 13, color="accent", bold=True, mono=True)
    d.text(26, 122, c["setup_body_narrow"], 12, color="muted", line_gap=5)

    # Entry chip inside Everyday zone
    d.box(26, 226, 308, 26, "card", radius=5, edge="edge", dash="4,3")
    d.text(180, 243, c["entry_pill"], 11, color="muted", bold=True, anchor="middle")

    # 3 Everyday Steps
    ys = [276, 376, 476]
    for i, (num, heading, body) in enumerate(c["steps_narrow"]):
        y = ys[i]
        focal = i == 0
        d.box(26, y, 308, 78, "focal_bg" if focal else "card", radius=8,
              edge="accent" if focal else "edge", stroke_width=1.5 if focal else 1)
        d.text(40, y + 24, f"{num}  {heading}", 14, color="accent" if focal else "ink", bold=True)
        d.text(40, y + 46, body, 12, color="muted", line_gap=5)

    # Loop bar at bottom of Everyday container
    d.text(180, 578, "↻ " + c["loop_narrow"], 11, color="accent", bold=True, anchor="middle")

    # 3. ANYTIME: check
    d.box(12, 624, 336, 108, "card", radius=8, edge="edge", dash="5,4")
    d.text(26, 646, c["check_tag"], 10, color="soft", bold=True, mono=True)
    d.text(26, 668, c["check_cmd"], 13, color="ink", bold=True, mono=True)
    d.text(26, 690, c["check_body_narrow"], 12, color="muted", line_gap=5)

    return d


def social():
    d = Drawing(
        1280,
        640,
        "light",
        "social-preview",
        "Project Logbook",
        "Keep rules, decisions and progress in your project folder across chats and AI apps.",
    )
    d.box(0, 0, 24, 640, "accent", radius=0)
    d.text(88, 104, "CONTINUITY FOR RESEARCH PROJECTS WITH AI", 28, color="accent", bold=True)
    d.text(84, 242, "Project Logbook", 104, bold=True)
    d.text(88, 332, "Close the chat. Keep the project.", 54, color="muted")
    d.box(88, 404, 1104, 168, "focal_bg", radius=16, edge="accent", stroke_width=2)
    d.text(124, 468, "Keep decisions, progress and rules in your folder", 40, bold=True)
    d.text(124, 526, "across chats, manual edits, and Claude · Codex · Antigravity.", 34, color="muted")
    return d


def diagram(kind, language, layout, theme):
    if kind == "story":
        return story_narrow(language, theme) if layout == "narrow" else story_wide(language, theme)
    return session_narrow(language, theme) if layout == "narrow" else session_wide(language, theme)


def images():
    for kind in ("story", "session"):
        for language in ("en", "vi"):
            for layout in ("wide", "narrow"):
                for theme in THEMES:
                    yield f"{kind}-{language}-{layout}-{theme}", diagram(kind, language, layout, theme)
    yield "social-preview", social()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--png", action="store_true")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    for name, drawing in images():
        (OUT / (name + ".svg")).write_text(drawing.svg(), encoding="utf-8", newline="\n")
        if args.png and name == "social-preview":
            drawing.png(OUT / (name + ".png"))
