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
        "title": "One stable project folder across many chat sessions",
        "title_narrow": "One project folder across many chats",
        "subtitle": "Project = Folder | Works with any folder-based AI app",
        "desc": (
            "Your local or cloud project folder acts as the stable structural foundation across "
            "Session 1, Session 2, and Session 3. Each chat session reads rules, progress, and "
            "decisions from the folder at the start, logs work and follows project rules during "
            "the session, and updates STATUS.md, DECISIONS.md, and session notes when closing so "
            "the next session picks up seamlessly in the same or another AI app."
        ),
        "sessions": [
            (
                "SESSION 1",
                "Start the work",
                [
                    ("Start:", "Read rules & status"),
                    ("Work:", "Open note, draft work"),
                    ("Close:", "Log progress & next step"),
                ],
                "Writes initial progress",
            ),
            (
                "SESSION 2",
                "Continue or switch AI",
                [
                    ("Start:", "Read folder, spot edits"),
                    ("Work:", "Follow rules & decisions"),
                    ("Close:", "Update status & decisions"),
                ],
                "Adds new results & rules",
            ),
            (
                "SESSION 3",
                "Pick up the next stage",
                [
                    ("Start:", "Recover full context"),
                    ("Work:", "Continue planned step"),
                    ("Close:", "Hand off to Session 4"),
                ],
                "Accumulates cleanly",
            ),
        ],
        "lbl_reads": "READS",
        "lbl_updates": "UPDATES",
        "lbl_new_chat": "New chat",
        "folder_tag": "PROJECT = YOUR FOLDER (STABLE STRUCTURE, DETAILS EVOLVE OVER TIME)",
        "folder_tag_narrow": "PROJECT = YOUR FOLDER",
        "folder_sub_narrow": "Stable structure; details accumulate each session",
        "folder_items": [
            ("Working rules", "AGENTS.md", "Goal, folders, limits & reading order"),
            ("Live progress", "STATUS.md", "Current files, next step & open items"),
            ("Key decisions", "DECISIONS.md", "Lasting choices & reasons you approved"),
            ("Session logs & files", "sessions/ + files", "Short session notes & edits you make yourself"),
        ],
    },
    "vi": {
        "title": "Một thư mục dự án xuyên suốt nhiều phiên chat",
        "title_narrow": "Một thư mục dự án qua nhiều phiên chat",
        "subtitle": "Dự án = Thư mục | Mọi ứng dụng AI đọc thư mục",
        "desc": (
            "Thư mục dự án trên máy tính hoặc đám mây đóng vai trò hạ tầng cấu trúc ổn định "
            "xuyên suốt Phiên 1, Phiên 2 và Phiên 3. Đầu mỗi phiên, AI đọc quy tắc, tiến độ và "
            "quyết định từ thư mục; trong phiên, AI làm việc theo quy trình và mở nhật ký; cuối "
            "phiên, AI cập nhật STATUS.md, DECISIONS.md và đóng nhật ký để phiên kế tiếp nối mạch "
            "ngay cả khi bạn đổi sang ứng dụng AI khác."
        ),
        "sessions": [
            (
                "PHIÊN 1",
                "Khởi động công việc",
                [
                    ("Đầu phiên:", "Đọc quy tắc & tiến độ"),
                    ("Làm việc:", "Mở nhật ký, triển khai"),
                    ("Cuối phiên:", "Ghi kết quả & bước tiếp"),
                ],
                "Lưu tiến độ ban đầu",
            ),
            (
                "PHIÊN 2",
                "Làm tiếp hoặc đổi AI",
                [
                    ("Đầu phiên:", "Đọc hồ sơ, soát tệp sửa"),
                    ("Làm việc:", "Giữ đúng quy trình cũ"),
                    ("Cuối phiên:", "Cập nhật tiến độ, quyết định"),
                ],
                "Bổ sung kết quả & quyết định",
            ),
            (
                "PHIÊN 3",
                "Chuyển sang giai đoạn mới",
                [
                    ("Đầu phiên:", "Nắm đủ bối cảnh ngay"),
                    ("Làm việc:", "Làm thẳng bước đã chốt"),
                    ("Cuối phiên:", "Bàn giao cho Phiên 4"),
                ],
                "Tích lũy mạch lạc dần",
            ),
        ],
        "lbl_reads": "ĐỌC",
        "lbl_updates": "CẬP NHẬT",
        "lbl_new_chat": "Phiên mới",
        "folder_tag": "DỰ ÁN = THƯ MỤC CỦA BẠN (CẤU TRÚC ỔN ĐỊNH, CHI TIẾT TÍCH LŨY DẦN)",
        "folder_tag_narrow": "DỰ ÁN = THƯ MỤC CỦA BẠN",
        "folder_sub_narrow": "Cấu trúc ổn định, chi tiết cập nhật qua từng phiên",
        "folder_items": [
            ("Quy tắc chung", "AGENTS.md", "Mục tiêu, thư mục, giới hạn & thứ tự đọc"),
            ("Tiến độ hiện tại", "STATUS.md", "Tệp đang dùng, bước tiếp & câu hỏi mở"),
            ("Quyết định đã chốt", "DECISIONS.md", "Các lựa chọn dài hạn kèm lý do của bạn"),
            ("Nhật ký & tệp dự án", "sessions/ + files", "Nhật ký từng phiên & phần bạn tự chỉnh sửa"),
        ],
    },
}

SESSION_COPY = {
    "en": {
        "title": "How a project runs across sessions",
        "subtitle": "Set up once | Chat normally every day | Check anytime",
        "desc": (
            "Run project-logbook setup once to agree on folders and rules. Every day, chat normally "
            "without invoking the skill: agents open and recover context while checking for outside edits "
            "or unfinished sessions, log work before editing, and close cleanly with updated next steps "
            "so the next chat in any folder-based AI app resumes right away. Run project-logbook "
            "check anytime to audit or upgrade rules."
        ),
        "setup_tag": "ONCE | START PROJECT",
        "setup_cmd": "project-logbook setup",
        "setup_body": "Asks up to 2 short rounds.\nProposes folders & rules.\nWaits for your yes first.",
        "setup_body_narrow": "Up to 2 short question rounds. Proposes folders\nand rules, then waits for your approval.",
        "check_tag": "ANYTIME | AUDIT / UPGRADE",
        "check_cmd": "project-logbook check",
        "check_body": "Finds contradictions, stale\ntasks, or rule updates.\nAsks before any repair.",
        "check_body_narrow": "Spots contradictions, stale tasks, or rule\nupdates, and asks before any repair.",
        "zone_tag": "EVERYDAY WORK - JUST CHAT NORMALLY (NO SKILL COMMAND NEEDED)",
        "zone_tag_narrow": "EVERYDAY WORK - CHAT NORMALLY",
        "entry_pill": "Outside edits / unfinished chat",
        "steps": [
            ("01", "Open & check", "Read rules, status, and\ndecisions. Spot manual\nedits or open notes.\nConfirm before acting."),
            ("02", "Work & log", "Start a session note\nbefore editing. Keep\nearlier draft versions\nuntouched."),
            ("03", "Close & hand off", "Close when done or\nwhen chat gets long.\nUpdate next step and\nunchecked items."),
        ],
        "steps_narrow": [
            ("01", "Open & check", "Read rules, status, and decisions. Spot manual\nedits or open notes; confirm before acting."),
            ("02", "Work & log", "Start a session note before editing. Keep\nearlier draft versions untouched."),
            ("03", "Close & hand off", "Close when done or when chat gets long.\nUpdate next step and unchecked items."),
        ],
        "loop_label": "NEXT CHAT (SAME OR DIFFERENT AI APP) STARTS HERE",
        "loop_narrow": "Next chat (same or other app) restarts at 01",
    },
    "vi": {
        "title": "Cách một dự án vận hành qua nhiều phiên",
        "subtitle": "Thiết lập 1 lần | Chat tự nhiên hằng ngày | Rà soát bất cứ lúc nào",
        "desc": (
            "Chạy project-logbook setup một lần để chốt thư mục và quy tắc. Hằng ngày, bạn chỉ cần "
            "trao đổi bình thường mà không cần gọi skill: AI tự đọc hồ sơ để nắm lại ngữ cảnh, kiểm tra "
            "tệp bạn tự sửa hoặc phiên chưa đóng, ghi nhật ký trước khi sửa tệp, rồi đóng phiên gọn gàng "
            "để phiên sau trên cùng ứng dụng hay ứng dụng AI khác tiếp nối ngay. Dùng project-logbook check "
            "bất cứ khi nào cần rà soát hoặc cập nhật quy tắc."
        ),
        "setup_tag": "MỘT LẦN | KHỞI TẠO",
        "setup_cmd": "project-logbook setup",
        "setup_body": "Hỏi tối đa 2 lượt ngắn.\nĐề xuất thư mục & quy tắc.\nChỉ tạo tệp khi bạn đồng ý.",
        "setup_body_narrow": "Hỏi tối đa 2 lượt ngắn. Đề xuất thư mục và\nquy tắc, chỉ tạo tệp khi bạn đồng ý.",
        "check_tag": "BẤT CỨ LÚC NÀO | RÀ SOÁT",
        "check_cmd": "project-logbook check",
        "check_body": "Tìm điểm vênh, việc cũ còn\ntồn hoặc bản cập nhật mới.\nHỏi ý kiến bạn trước khi sửa.",
        "check_body_narrow": "Tìm điểm vênh, việc cũ còn tồn hoặc bản\ncập nhật quy tắc; luôn hỏi trước khi sửa.",
        "zone_tag": "LÀM VIỆC HẰNG NGÀY - CHAT BÌNH THƯỜNG (KHÔNG CẦN GỌI SKILL)",
        "zone_tag_narrow": "LÀM VIỆC HẰNG NGÀY - CHAT TỰ NHIÊN",
        "entry_pill": "Tệp bạn tự sửa / phiên chưa đóng",
        "steps": [
            ("01", "Mở & nắm bối cảnh", "Đọc quy tắc, tiến độ &\nquyết định. Soát tệp tự\nsửa & phiên còn mở.\nXác nhận trước khi làm."),
            ("02", "Làm & ghi chép", "Mở nhật ký phiên trước\nkhi sửa tệp. Lưu bản\nthảo mới, không ghi đè\nbản cũ."),
            ("03", "Đóng & bàn giao", "Đóng phiên khi xong\nhoặc khi chat đã dài.\nCập nhật bước tiếp &\nphần chưa kiểm tra."),
        ],
        "steps_narrow": [
            ("01", "Mở & nắm bối cảnh", "Đọc quy tắc, tiến độ & quyết định. Soát tệp\ntự sửa & phiên mở; xác nhận trước khi làm."),
            ("02", "Làm & ghi chép", "Mở nhật ký phiên trước khi sửa tệp. Lưu\nbản thảo mới, không ghi đè bản cũ."),
            ("03", "Đóng & bàn giao", "Đóng phiên khi xong hoặc khi chat đã dài.\nCập nhật bước tiếp và phần chưa kiểm tra."),
        ],
        "loop_label": "PHIÊN MỚI (CÙNG HOẶC KHÁC ỨNG DỤNG AI) BẮT ĐẦU TẠI ĐÂY",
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

    def folder_card(self, x, y, w, h, tab_w=160, tab_h=14, fill="focal_bg", edge="accent", stroke_width=1.5):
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

    def masked_label(self, cx, cy, label, color="muted", bg="paper", size=10.5, pad_x=5, pad_y=3):
        est_w = max(40, int(len(label) * (size * 0.62)) + pad_x * 2)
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

    def icon_chat(self, x, y, color="soft"):
        c = self.colors[color]
        self.raw(
            f'<g aria-hidden="true" transform="translate({x},{y})" fill="none" stroke="{c}" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
            f'<rect x="0" y="0" width="20" height="15" rx="3.5"/>'
            f'<path d="M 5 15 L 3.5 19.5 L 10 15"/>'
            f'<line x1="4.5" y1="5.5" x2="15.5" y2="5.5"/>'
            f'<line x1="4.5" y1="9.5" x2="12" y2="9.5"/>'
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
    d = Drawing(960, 496, theme, slug, c["title"], c["desc"])

    # Header
    d.text(16, 34, c["title"], 22, bold=True)
    d.text(944, 33, c["subtitle"], 13, color="soft", anchor="end")
    d.line(16, 52, 944, 52, color="rule")

    # 3 Session cards geometry (x=16, 344, 672; w=272; y=72..268)
    xs = [16, 344, 672]
    w = 272
    top_y, card_h = 72, 196
    bot_y = top_y + card_h  # 268
    folder_y = 328          # gap = 60px for crisp bidirectional arrows

    # Horizontal progression arrows between Session 1 -> Session 2 -> Session 3 (drawn BEFORE boxes)
    for left_x in (288, 616):
        d.path(f"M {left_x} 166 L {left_x + 52} 166", color="connector", dash="4,3", arrow_end=True)
        d.text(left_x + 28, 152, c["lbl_new_chat"], 10.5, color="soft", anchor="middle")

    # Vertical bidirectional arrows between each session and the stable folder backbone
    for sx in xs:
        read_x = sx + 68
        upd_x = sx + 204
        read_edge = folder_y if read_x < 252 else folder_y + 14
        upd_edge = folder_y if upd_x < 252 else folder_y + 14
        # Folder -> Session (READS, upward, accent)
        d.path(f"M {read_x} {read_edge} L {read_x} {bot_y + 4}", color="accent", stroke_width=1.8, arrow_end=True)
        d.masked_label(read_x, 298, c["lbl_reads"], color="accent", size=10)
        # Session -> Folder (UPDATES, downward, connector)
        d.path(f"M {upd_x} {bot_y} L {upd_x} {upd_edge - 4}", color="connector", stroke_width=1.6, arrow_end=True)
        d.masked_label(upd_x, 298, c["lbl_updates"], color="soft", size=10)

    # Render the 3 session cards
    for idx, (tag, heading, steps, foot) in enumerate(c["sessions"]):
        sx = xs[idx]
        d.box(sx, top_y, w, card_h, "surface", radius=8, edge="edge")
        d.text(sx + 16, top_y + 26, tag, 11, color="accent" if idx == 1 else "soft", bold=True, mono=True)
        d.icon_chat(sx + w - 34, top_y + 13, color="accent" if idx == 1 else "soft")
        d.text(sx + 16, top_y + 52, heading, 15.5, bold=True)
        d.line(sx + 16, top_y + 64, sx + w - 16, top_y + 64, color="rule")

        # 3-step chain inside each session: Start -> Work -> Close
        for step_i, (step_lbl, step_txt) in enumerate(steps):
            ry = top_y + 88 + step_i * 26
            d.text(sx + 16, ry, step_lbl, 12.5, color="ink", bold=True)
            offset = 76 if language == "en" else 88
            d.text(sx + offset, ry, step_txt, 12.5, color="muted")

        # Bottom subtle pill summarizing what flows into the folder
        d.box(sx + 16, top_y + 160, w - 32, 24, "card", radius=4, edge="edge")
        d.text(sx + 26, top_y + 176, foot, 11.5, color="soft")

    # Full-width Focal Folder Backbone underneath all 3 sessions (PROJECT = FOLDER)
    d.folder_card(16, folder_y, 928, 154, tab_w=240, tab_h=14, fill="focal_bg", edge="accent", stroke_width=1.5)
    d.icon_folder(32, folder_y + 24, color="accent")
    d.text(62, folder_y + 38, c["folder_tag"], 11.5, color="accent", bold=True, mono=True)

    # 4 equal interior folder columns (x=32..928, total 896px -> 4 x 215px + 3 x 12px gaps)
    for idx, (label, fname, desc) in enumerate(c["folder_items"]):
        fx = 32 + idx * 227
        fy = folder_y + 56
        fw = 215
        fh = 84
        d.box(fx, fy, fw, fh, "card", radius=6, edge="edge")
        d.text(fx + 12, fy + 22, label, 13, bold=True)
        d.text(fx + 12, fy + 40, fname, 11, color="accent", bold=True, mono=True)
        # Wrap short desc cleanly across 2 lines if needed
        words = desc.split()
        line1, line2 = "", ""
        for word in words:
            if len(line1) + len(word) + 1 <= 28:
                line1 = (line1 + " " + word).strip()
            else:
                line2 = (line2 + " " + word).strip()
        d.text(fx + 12, fy + 58, line1 + ("\n" + line2 if line2 else ""), 11.5, color="muted", line_gap=4)

    return d


def story_narrow(language, theme):
    c = STORY_COPY[language]
    slug = f"story-{language}-narrow-{theme}"
    d = Drawing(360, 772, theme, slug, c["title"], c["desc"])

    # Header
    d.text(12, 26, c["title_narrow"], 15.5, bold=True)
    d.line(12, 38, 348, 38, color="rule")

    # Top focal Folder Hub on mobile so user immediately sees PROJECT = FOLDER
    d.folder_card(12, 48, 336, 176, tab_w=148, tab_h=12, fill="focal_bg", edge="accent", stroke_width=1.5)
    d.icon_folder(26, 68, color="accent")
    d.text(54, 82, c["folder_tag_narrow"], 11, color="accent", bold=True, mono=True)
    d.text(26, 102, c["folder_sub_narrow"], 12, color="muted")
    for idx, (label, fname, _desc) in enumerate(c["folder_items"]):
        col, row = idx % 2, idx // 2
        fx = 26 + col * 158
        fy = 114 + row * 48
        d.box(fx, fy, 150, 42, "card", radius=5, edge="edge")
        d.text(fx + 10, fy + 18, label, 12, bold=True)
        d.text(fx + 10, fy + 34, fname, 10, color="accent", bold=True, mono=True)

    # Bidirectional connector from Folder to Session Stack
    d.path("M 118 224 L 118 260", color="accent", stroke_width=1.8, arrow_end=True)
    d.masked_label(118, 242, c["lbl_reads"], color="accent", size=10)
    d.path("M 242 264 L 242 228", color="connector", stroke_width=1.6, arrow_end=True)
    d.masked_label(242, 242, c["lbl_updates"], color="soft", size=10)

    # 3 Session cards stacked cleanly vertically
    ys = [264, 434, 604]
    for idx, (tag, heading, steps, _foot) in enumerate(c["sessions"]):
        sy = ys[idx]
        if idx > 0:
            d.path(f"M 180 {ys[idx - 1] + 144} L 180 {sy - 4}", color="connector", dash="4,3", arrow_end=True)
        d.box(12, sy, 336, 144, "surface", radius=8, edge="edge")
        d.text(26, sy + 24, f"{tag} | {heading}", 12, color="accent" if idx == 1 else "ink", bold=True)
        d.line(26, sy + 34, 334, sy + 34, color="rule")
        for step_i, (step_lbl, step_txt) in enumerate(steps):
            ry = sy + 56 + step_i * 28
            d.text(26, ry, step_lbl, 12.5, color="ink", bold=True)
            offset = 88 if language == "en" else 104
            d.text(offset, ry, step_txt, 12.5, color="muted")

    return d


def session_wide(language, theme):
    c = SESSION_COPY[language]
    slug = f"session-{language}-wide-{theme}"
    d = Drawing(960, 420, theme, slug, c["title"], c["desc"])

    # Header
    d.text(16, 34, c["title"], 23, bold=True)
    d.text(944, 33, c["subtitle"], 13, color="soft", anchor="end")
    d.line(16, 52, 944, 52, color="rule")

    # Main Everyday Work outer container
    d.box(272, 72, 672, 332, "surface", radius=10, edge="edge")
    d.text(292, 98, c["zone_tag"], 11, color="accent", bold=True, mono=True)

    # Connectors drawn BEFORE inner cards
    d.path("M 232 148 L 268 148", color="connector", arrow_end=True)
    d.path("M 232 324 L 268 324", color="connector", dash="5,4", arrow_end=True)
    d.path("M 392 152 L 392 176", color="connector", dash="4,3", arrow_end=True)
    d.path("M 492 252 L 516 252", color="connector", arrow_end=True)
    d.path("M 716 252 L 740 252", color="connector", arrow_end=True)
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

    # Entry pill for outside edits / unfinished chats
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
        d.text(x + 42, 206, heading, 14.5, bold=True)
        d.text(x + 14, 234, body, 13, color="muted", line_gap=6)

    return d


def session_narrow(language, theme):
    c = SESSION_COPY[language]
    slug = f"session-{language}-narrow-{theme}"
    d = Drawing(360, 748, theme, slug, c["title"], c["desc"])

    # Header
    d.text(12, 28, c["title"], 16, bold=True)
    d.line(12, 42, 348, 42, color="rule")

    # Everyday container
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
    d.text(124, 526, "across chats, manual edits, and Claude, Codex, or Antigravity.", 34, color="muted")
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
