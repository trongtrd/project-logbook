"""Generate the English and Vietnamese README diagrams, Python 3.10+.

Run python tools/draw_images.py. Add --png on Windows with Pillow and
Segoe UI to refresh the 1280 x 640 social preview from the same drawing.
"""
import argparse
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "docs/images"
FONT = "'Segoe UI',Roboto,Arial,sans-serif"
THEMES = {
    "light": ("#ffffff", "#1f2937", "#465565", "#b9c3cd", "#fff3eb", "#a73a19"),
    "dark": ("#0d1117", "#edf2f7", "#bbc6d2", "#465565", "#301f19", "#ff996e"),
}
# Lines are intentionally short enough to use unchanged at phone width.
COPY = {
    "story": {
        "en": ("One report, three moments", "Library survey  /  Example", [
            ("Chat interrupted", "Section 2 stops halfway.\nThe session note stays\nopen.", "Status: open"),
            ("You edit in Word", "You correct section 1\nand save the unfinished\nreport.", "report_v2.docx"),
            ("A new chat checks", "It asks if the first chat\nis still working. Once you\nconfirm it stopped, it\nkeeps your edit in v3.", "report_v3.docx"),
        ]),
        "vi": ("Một báo cáo qua ba bước", "Ví dụ  /  Khảo sát tại thư viện", [
            ("Phiên bị ngắt", "Mục 2 còn viết dở.\nNhật ký phiên vẫn ở\ntrạng thái mở.", "Status: open"),
            ("Bạn sửa trong Word", "Bạn sửa mục 1 rồi\nlưu lại bản báo cáo\ncòn dang dở.", "report_v2.docx"),
            ("Phiên mới kiểm tra", "AI hỏi phiên trước còn\nchạy không. Khi bạn xác\nnhận phiên đã dừng, AI\ngiữ phần bạn sửa ở bản 3.", "report_v3.docx"),
        ]),
    },
    "session": {
        "en": ("How a session works", "The records stay in your folder", [
            ("Open", "Check for outside edits\nand open sessions.\nRead the current plan.", "STATUS.md"),
            ("Work", "Start a note before\nediting. Record progress\nafter each result.", "sessions/"),
            ("Close", "Record what remains\nunchecked. Update the\nnext step and run the\ncheck again.", "Status: closed"),
        ]),
        "vi": ("Một phiên làm việc", "Nhật ký nằm trong thư mục dự án", [
            ("Mở phiên", "Kiểm tra các thay đổi\nvà phiên còn mở.\nĐọc kế hoạch hiện tại.", "STATUS.md"),
            ("Làm việc", "Mở nhật ký trước khi\nsửa tệp. Cập nhật sau\nmỗi phần việc.", "sessions/"),
            ("Đóng phiên", "Ghi những gì chưa\nkiểm tra. Cập nhật\nbước tiếp theo rồi\nkiểm tra lại.", "Status: closed"),
        ]),
    },
}


class Drawing:
    def __init__(self, width, height, theme, title, desc):
        self.size = width, height
        self.colors = dict(zip(("paper", "ink", "muted", "edge", "band", "accent"), THEMES[theme]))
        self.parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
                      f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
                      f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>']
        self.shapes = []
        self.box(0, 0, width, height, "paper", 0)

    def box(self, x, y, w, h, fill, radius=10, edge=None):
        color = self.colors[fill]
        border = self.colors.get(edge)
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
                          f'fill="{color}" stroke="{border or "none"}"/>')
        self.shapes.append(("box", (x, y, x + w, y + h), radius, color, border))

    def text(self, x, y, text, size, color="ink", bold=False):
        fill = self.colors[color]
        for line in text.splitlines():
            self.parts.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
                              f'font-weight="{700 if bold else 400}" fill="{fill}">{escape(line)}</text>')
            self.shapes.append(("text", (x, y), line, size, fill, bold))
            y += size + 6

    def svg(self):
        return "\n".join([*self.parts, "</svg>", ""])

    def png(self, path):
        from PIL import Image, ImageDraw, ImageFont
        image = Image.new("RGB", self.size)
        canvas = ImageDraw.Draw(image)
        for kind, position, *args in self.shapes:
            if kind == "box":
                canvas.rounded_rectangle(position, *args)
            else:
                line, size, color, bold = args
                font = ImageFont.truetype("segoeuib.ttf" if bold else "segoeui.ttf", size)
                if position[0] + font.getlength(line) > self.size[0]:
                    raise ValueError("Text overflows: " + line)
                canvas.text(position, line, color, font=font, anchor="ls")
        image.save(path)


def diagram(kind, language, layout, theme):
    title, subtitle, cards = COPY[kind][language]
    desc = " ".join(" ".join(card) for card in cards).replace("\n", " ")
    narrow = layout == "narrow"
    d = Drawing(340 if narrow else 984, 512 if narrow else 322, theme, title, desc)
    if not narrow:
        d.text(12, 38, title, 29, bold=True)
        d.text(628, 37, subtitle, 18, "muted")
    for i, (heading, body, record) in enumerate(cards):
        x, y = (2, 2 + i * 172) if narrow else (10 + i * 326, 65)
        w, h = (336, 164) if narrow else (310, 245)
        d.box(x, y, w, h, "band" if i == 2 else "paper", edge="accent" if i == 2 else "edge")
        d.text(x + 16, y + 27 if narrow else y + 39, f"0{i+1}", 17 if narrow else 20, "accent", True)
        d.text(x + 54, y + 27 if narrow else y + 39, heading, 18 if narrow else 22, bold=True)
        d.text(x + 16, y + 54 if narrow else y + 83, body, 16 if narrow else 20, "muted")
        d.text(x + 16, y + h - 15 if narrow else y + h - 24, record, 16 if narrow else 19, "accent", True)
    return d


def social():
    d = Drawing(1280, 640, "light", "Project Logbook", "Keep decisions and next steps in your project folder.")
    d.box(0, 0, 24, 640, "accent", 0)
    d.text(90, 100, "A SKILL FOR CLAUDE CODE AND CODEX", 30, "accent", True)
    d.text(84, 244, "Project Logbook", 108, bold=True)
    d.text(90, 335, "Close the chat. Keep the project.", 57, "muted")
    d.box(86, 408, 1104, 155, "band", 18)
    d.text(122, 472, "Your next chat can see what changed", 43, bold=True)
    d.text(122, 526, "and where to pick up the work.", 43, bold=True)
    return d


def images():
    for kind in COPY:
        for language in COPY[kind]:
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
