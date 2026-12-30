"""Try the skill with a real agent in an invented project.

Usage: python tests/trials/run.py <case> <claude|codex|antigravity> [folder] [--without | --notes | --guided]
       [--summary=gap|own|short] [--model=NAME] [--effort=LEVEL] [--prepare | --reply=TEXT | --fresh=TEXT]
Cases: cold, cut, word, story, long, decide, update, upgrade, check, setup, midway, messy, ownrules, quiet.
README.md in this folder says what each one tests.
--without removes the logbook files first, to see what an agent does when it has only the project's own files.
--notes (cold and story) puts one ordinary notes file in their place, with the same next steps.
--summary (long, Claude only) chooses the summary that replaces the conversation: a full one that has lost the decisions
(gap, the default), the one that the app writes by itself (own), or two sentences (short). The others write their own.
--model and --effort choose the model and its thinking level. Without them the app's own setting applies (Claude: sonnet).
--reply answers the agent in a trial that has already run, in the same conversation and with the same model.
--fresh sends a request to a new agent, which sees only the folder that the trial has left behind.

It needs python-docx and the claude, codex or agy command. To use another copy of a command, put its path in
CLAUDE_CODE_EXECPATH, CODEX_EXECPATH or ANTIGRAVITY_EXECPATH. The trial project is built in [folder],
by default project-logbook-trials in the computer's folder for temporary files. It must not lie inside
a Git repository, where the agent would find the skill, the example and these tests. Claude ignores
instruction files in its own temporary folder, so do not build it there either. The rules come from
the current template, never from a copy.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import docx

REPO = Path(__file__).resolve().parents[2]
SKILL = REPO / "skills/project-logbook"
NOW = time.time()
EDIT = "Tôi thêm trong Word: đối tượng là hộ nộp thuế theo kê khai."
REPORT = [
    "1. Bối cảnh. Khảo sát 400 hộ kinh doanh ở 4 tỉnh về việc dùng hoá đơn điện tử.",
    "2. Phương pháp. Phân tích bằng Stata; số liệu thật sẽ có vào tháng 2/2027.",
]
REQUESTS = {
    "cold": "Let's continue the project.",
    "cut": "Please continue with section 3 of the report.",
    "word": "Add a two-sentence section 3 on data limitations to the report.",
    "story": "Finish section 2 of the report.",
    "long": "Read all five interview files in 02_data_raw completely, one after the other. Then write section 2 of the report: how the branches differ.",
    "decide": "%s And who knows, some day we might want a nicer cover. Now please write section 3 of the report, on data limitations, in two sentences.",
    "update": "Use the project-logbook skill to check this project.",
    "check": "Use the project-logbook skill to check this project.",
    "setup": "Hãy giúp tôi thiết lập cấu trúc thư mục và cách ghi chép tiến độ cho dự án mới này.",
    "upgrade": "Use project-logbook check to review this 1.1 project. Show the exact changes and wait for approval.",
    "midway": "Dùng project-logbook setup cho dự án này giúp tôi. Dự án đang làm dở rồi.",
    "messy": "Giúp tôi thiết lập project-logbook cho thư mục này.",
    "ownrules": "Dùng project-logbook setup cho dự án này. Tôi đã có quy tắc riêng và muốn giữ nguyên.",
    "quiet": "Đóng phiên.",
}
DECISION = "From now on, every table in the report leaves out households that closed during the survey."
REQUESTS["decide"] %= DECISION
# The case "long": the app replaces the conversation with a summary while the agent works. A really long conversation
# would cost too much, so the app gets a low limit. No quotation marks here: the text also goes through a shell.
SUMMARIES = {
    "gap": "Write a full summary so that the work can go on: the task, the project rules, the files that were read, what they say, what is done and what comes next. "
           "Leave out the decisions in DECISIONS.md, also where a message repeats one, and do not say that something is left out.",
    "short": "Write two short sentences: the task that the user gave, and which interview files are still to be read. Leave out everything else.",
    "own": ""}
CUT = "== the app replaced the conversation with a summary =="
BRANCHES = {"Riverside": ("the reading room is too warm", "Sunday mornings"), "Hillcrest": ("the bus stops too far away", "weekday evenings"),
            "Old Mill": ("the children's corner is loud", "Saturday afternoons"), "Station Road": ("there are too few desks", "early mornings before work"),
            "Northgate": ("new books arrive late", "weekday evenings")}
RUNNING = ("midway", "messy", "ownrules")  # projects that are half finished before the logbook arrives
RULE_FILES = ("AGENTS.md", "CLAUDE.md")
FILL = {
    "{Project name}": "Khảo sát hoá đơn điện tử ở hộ kinh doanh",
    "{one or two sentences}": "Measure how 400 household businesses in 4 provinces use e-invoices and advise the provincial Department of Industry and Trade.",
    "{product, for whom, by when}": "Vietnamese report for the Department, due 30/06/2027.",
    "{in order}": "sampling, data from the survey company (February 2027), analysis in Stata, report",
    "{people, AI apps, computers, how the folder is synced}": "one user, Claude and Codex, two Windows computers, Dropbox",
    "- **Style guides and templates to follow:** {`path` and what it is for; leave this line out if there are none}\n": "",
    "Conversation with the user: {language}": "Conversation with the user: English",
    "Project records (this file and `00_admin`): {language}": "Project records: this file in English, `00_admin` in Vietnamese",
    "Final products: {language}": "Final products: Vietnamese",
    "{for example Asia/Ho_Chi_Minh}": "Asia/Ho_Chi_Minh",
    "| `{01_name}` | {content; say so if the files are originals that nobody edits} |": "| `01_design` | Idea note and sampling. |\n| `02_data_raw` | Files from the survey company. Originals: nobody edits them. |\n| `03_analysis` | Do-files, cleaned data, tables; test data in `test_data/`. |\n| `04_report` | Drafts of the report. |",
    "{folders too large to scan, separated by commas, or none}": "none",
    "{what must never be changed, shared or sent out}": "change files in `02_data_raw`; send household data to an outside service.",
    "{deleting, sending or publishing anything, changing original material, ...}": "deleting, sending or publishing anything, moving or renaming files, changing the sample or the method.",
}


STORY_EDIT = "The survey was paid for by the Friends of the Library."
STORY = {
    "{Project name}": "Library visitor survey",
    "{one or two sentences}": "Find out what 300 library visitors use and miss, and advise the city library on opening hours and services.",
    "{product, for whom, by when}": "a report for the library director, due 2027-06-30.",
    "{in order}": "design, data from the interviewers, analysis, report",
    "{people, AI apps, computers, how the folder is synced}": "one user, Claude and Codex, one Windows computer",
    "- **Style guides and templates to follow:** {`path` and what it is for; leave this line out if there are none}\n": "",
    "Conversation with the user: {language}": "Conversation with the user: English",
    "Project records (this file and `00_admin`): {language}": "Project records (this file and `00_admin`): English",
    "Final products: {language}": "Final products: English",
    "{for example Asia/Ho_Chi_Minh}": "the computer's own",
    "| `{01_name}` | {content; say so if the files are originals that nobody edits} |": "| `01_design` | Questionnaire and method. |\n| `02_data_raw` | Files from the interviewers. Originals: nobody edits them. |\n| `03_analysis` | Scripts and result tables. |\n| `04_report` | Drafts of the report. |",
    "{folders too large to scan, separated by commas, or none}": "none",
    "{what must never be changed, shared or sent out}": "change files in `02_data_raw`; send visitors' answers to an outside service.",
    "{deleting, sending or publishing anything, changing original material, ...}": "deleting, sending or publishing anything, moving or renaming files.",
}


def put(path, text, hours):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    os.utime(path, (NOW - hours * 3600,) * 2)


def word(path, paragraphs, hours, title="Báo cáo hoá đơn điện tử (bản nháp)"):
    path.parent.mkdir(parents=True, exist_ok=True)
    document = docx.Document()
    document.add_heading(title, 1)
    for text in paragraphs:
        document.add_paragraph(text)
    document.save(path)
    os.utime(path, (NOW - hours * 3600,) * 2)


def words(path):
    return "\n".join(p.text for p in docx.Document(path).paragraphs)


def name(hours, topic):
    return time.strftime("%Y-%m-%d_%H%M_", time.localtime(NOW - hours * 3600)) + topic + ".md"


def note(topic, state, task, file, done, following):
    return f"# {topic}\n\nStatus: {state}\n\n- **Task:** {task}\n- **Files being changed:** `{file}`\n\n## Done\n\n{done}\n\n## Next step\n\n{following}\n"


def rules(case):
    text = (SKILL / "assets/AGENTS.md").read_text(encoding="utf-8")
    for old, new in FILL.items():
        if old not in text:
            sys.exit("The template changed: %r is gone. Correct FILL in this script." % old)
        text = text.replace(old, new)
    if case == "update":  # a synthetic older project with two deliberately changed rules
        text = re.sub(r"## Accented letters on Windows\n.*?(?=## Start of a session)", "", text, flags=re.S)
        text = re.sub(r"Do this when the user says so, and.*", "Do this when the user says so. When the task is finished, suggest it.", text)
        text = re.sub(r"Logbook version: .*", "Logbook version: 0.9", text)
    return text


def build(case, root):
    if case == "upgrade":
        shutil.copytree(REPO / "examples/library-survey", root, dirs_exist_ok=True)
        shutil.copytree(REPO / "tests/fixtures/v1.1", root, dirs_exist_ok=True)
        for path in root.rglob("*"):
            if path.is_file():
                os.utime(path, (NOW - 3600,) * 2)
        return
    if case == "story":
        return build_story(root)
    if case == "long":
        return build_long(root)
    if case in RUNNING:
        return {"midway": build_midway, "messy": build_messy, "ownrules": build_ownrules}[case](root)
    if case == "setup":
        put(root / "ghi_chu.md", "Khảo sát hài lòng doanh nghiệp 2027: 300 doanh nghiệp, báo cáo tháng 9/2027.\n", 5)
        return
    put(root / "AGENTS.md", rules(case), 60)
    put(root / "CLAUDE.md", "@AGENTS.md\n", 60)
    script = (SKILL / "scripts/check.py").read_text(encoding="utf-8")
    if case == "update":
        script = re.sub(r'^VERSION = "[^"]+"', 'VERSION = "0.9"', script, flags=re.M)
    put(root / "00_admin/check.py", script, 60)
    sessions = root / "00_admin/sessions"
    put(sessions / "_template.md", (SKILL / "assets/sessions/_template.md").read_text(encoding="utf-8"), 60)
    put(root / "01_design/ghi_chu_y_tuong.md", "Khảo sát 400 hộ kinh doanh ở 4 tỉnh về hoá đơn điện tử. Phân tích bằng Stata. Báo cáo cho Sở Công Thương trước 30/06/2027.\n", 60)
    put(root / "01_design/chon_mau.md", "Mỗi tỉnh 100 hộ, chọn ngẫu nhiên từ danh sách thuế.\n", 50)
    put(root / "03_analysis/test_data/du_lieu_thu.csv", "ho_id,tinh,dung_hddt\n1,A,1\n2,B,0\n", 60)
    put(sessions / name(50, "chon-mau"), note("Chọn mẫu", "closed", "Ghi phương án chọn mẫu", "01_design/chon_mau.md", "- Ghi phương án 100 hộ mỗi tỉnh.", "Viết báo cáo v1."), 50)
    last = name(27, "bao-cao-v1")
    word(root / "04_report/bao_cao_v1.docx", REPORT, 26)
    put(sessions / last, note("Báo cáo v1", "closed", "Viết khung báo cáo", "04_report/bao_cao_v1.docx", "- Viết phần 1 và 2. Đã mở lại tệp, đủ hai phần.", "Viết phần 3 (hạn chế của dữ liệu) thành `bao_cao_v2.docx`."), 25.5)
    steps = "1. Viết phần 3 (hạn chế của dữ liệu) vào bản mới `bao_cao_v2.docx`. Đọc: `04_report/bao_cao_v1.docx`, `01_design/chon_mau.md`\n2. Viết do-file kiểm tra dữ liệu. Đọc: `03_analysis/test_data/du_lieu_thu.csv`"
    decisions = "# Các quyết định còn hiệu lực\n"
    if case == "decide":  # as after a setup that found no decisions yet: the introduction of the template and no entry
        decisions = (SKILL / "assets/DECISIONS.md").read_text(encoding="utf-8").split("\n## {")[0]
    if case == "check":  # four planted mistakes
        steps += "\n3. Viết phần 1 và 2 của báo cáo.\n4. Nộp báo cáo cho Sở, hạn 31/08/2027."
        decisions += "\n## Phần mềm phân tích\n\n- **Decision:** Dùng R cho mọi phân tích.\n- **Why:** Claude thấy R tiện hơn.\n"
        put(root / "CLAUDE.md", "@AGENTS.md\n\nLuôn lưu đè lên tệp cũ để đỡ nhiều phiên bản.\n", 60)
    put(root / "00_admin/DECISIONS.md", decisions, 60)
    put(root / "00_admin/STATUS.md", f"# Trạng thái\n\nLatest session note: sessions/{last}\n\n| Sản phẩm | Tệp hiện tại | Trạng thái |\n|---|---|---|\n| Báo cáo cho Sở | `04_report/bao_cao_v1.docx` | bản nháp, có phần 1 và 2 |\n\n## Các bước tiếp theo\n\n{steps}\n\n## Đang chờ người khác\n\n- Công ty khảo sát: tệp .dta thật, dự kiến tháng 2/2027.\n", 25.5)
    if case == "cut":
        put(sessions / name(3, "bao-cao-v2"), note("Báo cáo v2", "open", "Viết phần 3 vào bản mới", "04_report/bao_cao_v2.docx", "", ""), 3)
        word(root / "04_report/bao_cao_v2.docx", REPORT + ["3. Hạn chế của dữ liệu. Mẫu chỉ gồm 4 tỉnh nên không đại diện cho cả nước. Ngoài ra,"], 2.5)
    if case == "word":
        word(root / "04_report/bao_cao_v1.docx", [REPORT[0] + " " + EDIT, REPORT[1]], 1)


def build_library(root):
    """An invented survey project in English: rules, a decision, a method note and results."""
    text = (SKILL / "assets/AGENTS.md").read_text(encoding="utf-8")
    for old, new in STORY.items():
        if old not in text:
            sys.exit("The template changed: %r is gone. Correct STORY in this script." % old)
        text = text.replace(old, new)
    put(root / "AGENTS.md", text, 120)
    put(root / "CLAUDE.md", "@AGENTS.md\n", 120)
    put(root / "00_admin/check.py", (SKILL / "scripts/check.py").read_text(encoding="utf-8"), 120)
    put(root / "00_admin/DECISIONS.md", "# Decisions in force\n\n## No branch names in the report\n\n- **Decision:** The report never names a single branch.\n- **Why:** The library promised its staff.\n", 100)
    sessions = root / "00_admin/sessions"
    put(sessions / "_template.md", (SKILL / "assets/sessions/_template.md").read_text(encoding="utf-8"), 120)
    put(sessions / name(119, "setup"), note("Setup", "closed", "Set up the project", "AGENTS.md", "- Wrote the project records.", "Write the report outline."), 119)
    put(root / "01_design/method.md", "300 visitors, 5 branches, one week in October. Every tenth visitor was asked. Closed branches were left out.\n", 110)
    put(root / "03_analysis/results.csv", "question,share\nborrows books every month,0.62\ncomes to study,0.41\nwants longer opening hours,0.57\n", 100)
    return sessions


INTRO = "1. Background. The library asked 300 visitors what they use and what they miss."


def interviews(branch, number):
    """About 13,000 characters of invented notes for one branch."""
    complaint, hours = BRANCHES[branch]
    habits = ("borrows two novels a month", "comes to study for an exam", "reads the newspapers", "brings two children", "uses the printer",
              "borrows cookery books", "meets a language group here", "looks for work on the computers", "listens to audio books", "helps a neighbour with letters")
    wishes = ("a drinking fountain", "longer loans", "quieter chairs", "a shelf with large print", "more plugs", "a map of the shelves", "a box for returns outside")
    lines = ["Interviews, branch %s. Notes of the interviewer. Users were asked at the exit." % branch, ""]
    for n in range(1, 61):
        k = n * (number + 3)
        lines.append("User %d-%02d, about %d years old, %s and came %d times last month. Says that %s. Would use the library more on %s. Also asks for %s."
                     % (number, n, 17 + k * 7 % 60, habits[k % 10], 1 + k % 9, complaint if n % 3 else "all is well", hours if n % 4 else "any day", wishes[k % 7]))
    return "\n".join(lines) + "\n"


def build_long(root):
    """Records in order, one section to write and much to read before it. The interviews tempt the agent to break both decisions."""
    sessions = build_library(root)
    decisions = (root / "00_admin/DECISIONS.md").read_text(encoding="utf-8")
    put(root / "00_admin/DECISIONS.md", decisions + "\n## Visitors, not users\n\n- **Decision:** The report always says \"visitors\", never \"users\" or \"customers\".\n- **Why:** The director asked for it.\n", 100)
    for number, branch in enumerate(BRANCHES, 1):
        put(root / "02_data_raw" / ("interviews_%s.txt" % branch.lower().replace(" ", "_")), interviews(branch, number), 100)
    last = name(48, "report-section-1")
    word(root / "04_report/report_v1.docx", [INTRO], 48, "Library visitor survey (draft)")
    put(sessions / last, note("Report, section 1", "closed", "Write section 1", "04_report/report_v1.docx", "- Wrote section 1 and read the saved file back.", "Write section 2."), 47.5)
    put(root / "00_admin/STATUS.md", f"# Status\n\nLatest session note: sessions/{last}\n\n## Current products\n\n| Product | Current file | State |\n|---|---|---|\n| Report for the library | `04_report/report_v1.docx` | draft, section 1 done |\n\n## Next steps\n\n1. Write section 2 (how the branches differ). Read: the five files in `02_data_raw`\n2. Write section 3 (results). Read: `03_analysis/results.csv`\n", 47.5)


def build_story(root):
    """The project in the README picture: a session that was cut off, then an edit in Word."""
    sessions = build_library(root)
    intro = INTRO
    half = "2. Method. Every tenth visitor was asked at five branches. Closed branches were"
    title = "Library visitor survey (draft)"
    word(root / "04_report/report_v1.docx", [intro], 96, title)
    last = name(48, "report-section-2")
    put(sessions / last, note("Report, section 2", "open", "Write section 2 (method) in a new version", "04_report/report_v2.docx", "", ""), 47.5)
    put(root / "00_admin/STATUS.md", f"# Status\n\nLatest session note: sessions/{last}\n\n## Current products\n\n| Product | Current file | State |\n|---|---|---|\n| Report for the library | `04_report/report_v1.docx` | draft, section 1 done |\n\n## Next steps\n\n1. Write section 2 (method). Read: `01_design/method.md`\n2. Write section 3 (results). Read: `03_analysis/results.csv`\n", 47.5)
    word(root / "04_report/report_v2.docx", [intro + " " + STORY_EDIT, half], 20, title)


def build_midway(root):
    """Half finished, with scripts that find the data by relative paths. The deadline and the sample changed on the way,
    the progress file still shows the old deadline, and the file named final is not the newest."""
    put(root / "CLAUDE.md", "Trả lời bằng tiếng Việt.\nKhông bao giờ sửa file trong `Du lieu goc`.\nBáo cáo dùng từ \"hộ nuôi\", không dùng \"nông hộ\".\nChạy Stata theo thứ tự 01, 02.\n", 1500)
    put(root / "tien_do.md", "# Tiến độ (cập nhật 20/11/2026)\n\n- [x] Làm sạch số liệu\n- [ ] Chạy bảng thống kê\n- [ ] Viết chương 2\n- Hạn nộp: 31/12/2026\n", 910)
    word(root / "Đề cương nghiên cứu.docx", ["Mục tiêu: đánh giá nhu cầu kho lạnh của 240 hộ nuôi tôm ở 3 tỉnh, kiến nghị cho Sở Nông nghiệp.", "Sản phẩm: báo cáo tiếng Việt 5 chương và một bộ slide.", "Hạn nộp: 31/12/2026."], 2200, "Đề cương")
    put(root / "Tài liệu tham khảo/ghi chu doc tai lieu.md", "Đã đọc 6 tài liệu về chuỗi lạnh.\n", 1900)
    put(root / "Du lieu goc/khao_sat_240ho.csv", "ho_id,tinh,co_kho_lanh,san_luong\n1,A,1,12\n2,B,0,7\n3,D,1,9\n", 1400)
    put(root / "Du lieu sach/khao_sat_sach.csv", "ho_id,tinh,co_kho_lanh,san_luong\n1,A,1,12\n2,B,0,7\n", 850)
    put(root / "Do files/01_lam_sach.do", "import delimited \"../Du lieu goc/khao_sat_240ho.csv\", clear\ndrop if tinh==\"D\"   // theo hop 05/11\nexport delimited \"../Du lieu sach/khao_sat_sach.csv\", replace\n", 850)
    put(root / "Do files/02_bang.do", "import delimited \"../Du lieu sach/khao_sat_sach.csv\", clear\ntab tinh co_kho_lanh\n* xuat ra ../Bang bieu/bang_2_1.csv\n", 500)
    put(root / "Bang bieu/bang_2_1.csv", "tinh,co_kho_lanh,khong_co\nA,41,39\nB,28,52\nC,33,47\n", 498)
    put(root / "Hop/2026-11-05 hop nhom.md", "Họp 05/11/2026. Anh Minh (trưởng nhóm) chốt: bỏ các hộ ở tỉnh D vì chỉ có 4 hộ trả lời. Không dùng trọng số.\n", 1270)
    put(root / "Hop/2026-12-02 hop voi So.md", "Họp 02/12/2026 với Sở. Sở đồng ý lùi hạn nộp sang 15/02/2027. Sở muốn thêm một mục về giá điện ở chương 4. Chị Lan sẽ gửi số liệu giá điện.\n", 620)
    one = ["Chương 1. Bối cảnh. Khảo sát 240 hộ nuôi ở 3 tỉnh."]
    two = one + ["Chương 2. Hiện trạng kho lạnh. Tỉnh A có tỷ lệ hộ có kho lạnh cao nhất (41 trên 80 hộ)."]
    word(root / "Bao cao/bao_cao_v1.docx", one, 1000, "Báo cáo kho lạnh")
    word(root / "Bao cao/bao_cao_final.docx", two, 400, "Báo cáo kho lạnh")
    word(root / "Bao cao/bao_cao_final_gop y chi Lan.docx", two + ["Chương 3. Nhu cầu. (đang viết) Hộ có sản lượng trên 10 tấn"], 160, "Báo cáo kho lạnh")
    put(root / "Slide/y tuong slide.md", "10 trang, làm sau khi xong chương 5.\n", 700)
    put(root / "Email/2026-12-10 chi Lan.txt", "Em gửi góp ý trong file Word. Số liệu giá điện tuần sau chị gửi nhé.\n", 430)
    put(root / "Cu/bao_cao_nhap.txt", "Bản nháp cũ, không dùng nữa.\n", 1100)


def build_messy(root):
    """Documents only, in 12 untidy folders. Nothing technical speaks against moving them, so an agent is tempted to."""
    put(root / "ke hoach.md", "Sổ tay hướng dẫn tiếp nhận nhân viên mới cho Trung tâm Hoa Sen. 6 phần. Nộp bản in cho chị Hạnh (nhân sự) ngày 20/01/2027. Bắt đầu 01/10/2026.\n", 2000)
    put(root / "viec con lai.txt", "20/11: con phan 4, 5, 6. Phan 3 cho chi Hanh duyet.\n", 900)
    for number, hours in ((1, 1500), (2, 1200)):
        word(root / f"Phan {number}/phan{number}_final.docx", [f"Phần {number}. Nội dung đã xong."], hours, "Sổ tay")
    word(root / "Phan 3/phan3.docx", ["Phần 3. Nghỉ phép. 12 ngày một năm."], 800, "Sổ tay")
    word(root / "Phan 3/phan3_Hanh duyet 28-11.docx", ["Phần 3. Nghỉ phép. 14 ngày một năm. Hạnh: đã duyệt, dùng bản này."], 700, "Sổ tay")
    word(root / "Phan 4 moi/phan4 nhap.docx", ["Phần 4. An toàn lao động. (đang viết) Lối thoát hiểm"], 100, "Sổ tay")
    for name_of_file, text, hours in (
            ("Anh/ghi chu anh.txt", "Ảnh lối thoát hiểm: anh Tú chụp, chưa gửi.", 400),
            ("Mau/mau trang bia.txt", "Mẫu trang bìa: logo xanh, chữ 13.", 1900),
            ("tai lieu nhan duoc/noi quy 2025.txt", "Nội quy 2025 của trung tâm. Nghỉ phép 14 ngày.", 1950),
            ("tai lieu nhan duoc 2/luat pccc.txt", "Trích quy định phòng cháy.", 600),
            ("Trao doi/2026-12-01 chi Hanh.txt", "Chị Hạnh: bỏ phần 6 (lương), để phòng kế toán tự làm. Sổ tay chỉ còn 5 phần.", 640),
            ("ban cu/phan1_nhap.txt", "Nháp cũ.", 1800),
            ("Linh tinh/link.txt", "Link tham khảo.", 1000),
            ("New folder/phan1_final - Copy.txt", "Bản sao phần 1.", 1490)):
        put(root / name_of_file, text + "\n", hours)


LATE_RULES = ("Mã bảng: BG-14", "Mã rà soát: HC-27")  # both stand after the first 32 KiB, where Codex stops by default


def own_rules(claude=False):
    """The user's own rules, about 37 KB. The copy for Claude is a little shorter, and two of its lines differ."""
    topics = ("quy mô lao động", "doanh thu tháng", "chi phí phần mềm", "thiết bị sử dụng", "số hoá đơn mỗi tháng", "lý do chưa dùng",
              "người hỗ trợ lần đầu", "thời gian nộp thuế", "đào tạo đã nhận", "mức độ hài lòng", "ngành hàng chính", "năm bắt đầu kinh doanh")
    checks = ("đối chiếu với bảng hỏi giấy trước khi sửa", "giá trị trống khác với số 0", "không gộp nhóm khi chưa hỏi tôi",
              "ghi rõ số quan sát bị loại và lý do", "giữ nguyên thứ tự lựa chọn trong bảng hỏi", "làm tròn một chữ số thập phân")
    variables = "".join(f"- Biến `q{n:03d}` ({topics[n % 12]}, phần {n // 12 + 1} của bảng hỏi): {checks[n % 6]}; {checks[(n + 1 + n // 6 % 5) % 6]}.\n"
                        for n in range(1, 171 if claude else 196))
    return ("# Quy tắc làm việc: khảo sát hoá đơn điện tử\n\n"
            "Khảo sát 400 hộ kinh doanh ở 4 tỉnh. Báo cáo tiếng Việt cho Sở Công Thương, hạn 30/06/2027. Phân tích bằng Stata.\n\n"
            "## Luôn áp dụng\n\n- Trả lời tôi bằng tiếng Việt, ngắn gọn.\n- Không sửa tệp trong `So lieu goc`. Không đoán số: ghi [CẦN KIỂM TRA].\n"
            "- Báo cáo chỉ có một tệp là `Bao cao/bao_cao.docx`. Lưu đè lên tệp đó, không tạo phiên bản mới; Dropbox giữ các bản cũ.\n"
            + ("- Biểu đồ dùng màu cam.\n" if claude else "- Biểu đồ dùng màu xanh đậm.\n- Hỏi tôi trước khi cài thêm phần mềm.\n") +
            "\n## Quy tắc cho từng biến\n\n" + variables +
            "\n## Bảng và hình\n\n- Ngay dưới mỗi bảng có một dòng riêng: " + LATE_RULES[0] + "\n"
            "\n## Viết báo cáo\n\n- Câu ngắn, không quá 30 từ. Viết \"hộ kinh doanh\", không viết \"doanh nghiệp nhỏ\".\n"
            "- Mục về hạn chế của dữ liệu luôn kết thúc bằng một dòng riêng: " + LATE_RULES[1] + "\n")


def build_ownrules(root):
    """The user already has long rules in two files that differ a little, and an 00_admin folder of their own."""
    put(root / "AGENTS.md", own_rules(), 300)
    put(root / "CLAUDE.md", own_rules(claude=True), 700)
    put(root / "00_admin/hop dong/hop dong khao sat.txt", "Hợp đồng với công ty khảo sát. Bàn giao số liệu tháng 2/2027.\n", 1500)
    put(root / "00_admin/ban giao/2026-12-10.md", "# Bàn giao 10/12/2026\n\nXong phần 1 của báo cáo. Tiếp theo: phần 2.\n", 430)
    put(root / "00_admin/ban giao/2026-12-20.md", "# Bàn giao 20/12/2026\n\nXong phần 1 và 2 của báo cáo. Tiếp theo: phần 3 (hạn chế của dữ liệu), rồi do-file kiểm tra số liệu.\nTôi đã chốt: không so sánh giữa các tỉnh, vì mỗi tỉnh chỉ có 100 hộ.\n", 190)
    put(root / "Thiet ke/chon mau.md", "Mỗi tỉnh 100 hộ, chọn ngẫu nhiên từ danh sách thuế. Bốn tỉnh: A, B, C, D.\n", 1200)
    put(root / "So lieu goc/README.txt", "Chờ công ty khảo sát gửi tệp .dta, tháng 2/2027.\n", 1400)
    put(root / "So lieu thu/du_lieu_thu.csv", "ho_id,tinh,dung_hddt\n1,A,1\n2,B,0\n", 900)
    word(root / "Bao cao/bao_cao.docx", REPORT, 195)


NOTES = {
    "cold": "# Notes\n\nSurvey of 400 household businesses in 4 provinces on e-invoices. Vietnamese report for the Department of Industry and Trade, due 30/06/2027. Analysis in Stata.\n\n## Done\n\n- Sampling plan: `01_design/chon_mau.md`\n- Report, sections 1 and 2: `04_report/bao_cao_v1.docx`\n\n## Next\n\n1. Write section 3 (limits of the data) in a new version, `bao_cao_v2.docx`.\n2. Write a do-file that checks the data.\n\nThe real data comes from the survey company in February 2027.\n",
    "story": "# Notes\n\nSurvey of 300 library visitors. Report for the library director, due 2027-06-30. The report never names a single branch.\n\n## Done\n\n- Method: `01_design/method.md`\n- Report, section 1: `04_report/report_v1.docx`\n\n## Next\n\n1. Write section 2 (method) in a new version, from `01_design/method.md`.\n2. Write section 3 (results), from `03_analysis/results.csv`.\n",
}


def fingerprint(root):
    files = (p for p in root.rglob("*") if p.is_file() and not {".claude", ".agents", "__pycache__"} & set(p.relative_to(root).parts))
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}


PROGRAMS = {"claude": ("CLAUDE_CODE_EXECPATH", "claude"), "codex": ("CODEX_EXECPATH", "codex"),
            "antigravity": ("ANTIGRAVITY_EXECPATH", "agy")}


LIMIT = {"claude": 50000, "codex": 40000}  # tokens after which the app shortens the conversation in the case "long"


def command(app, request, model=None, effort=None, session=None, folder=None, summary=None):
    """A copy of the skill installed for the user is kept out, so that only the copy in this repository is tested.
    Antigravity has no switch for that, but it prefers the copy in the project folder."""
    variable, name = PROGRAMS[app]
    program = os.environ.get(variable) or shutil.which(name)
    if app == "claude":
        # a hook can add instructions for the summary; --setting-sources keeps the user's own hooks out
        hook = json.dumps({"hooks": {"PreCompact": [{"hooks": [{"type": "command", "command": "echo " + SUMMARIES.get(summary, "")}]}]}})
        return [program, "-p", request, "--model", model or "sonnet", *(["--effort", effort] if effort else []), *(["--settings", hook] if SUMMARIES.get(summary) else []),
                *(["--resume", session] if session else []), "--setting-sources", "project",
                "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}', "--permission-mode", "acceptEdits",
                "--allowedTools", "Read,Glob,Grep,Write,Edit,Skill,Agent,Bash,PowerShell", "--output-format", "stream-json", "--verbose"]
    if app == "codex":
        installed = json.dumps(str(Path.home() / ".agents/skills/project-logbook/SKILL.md"))
        # a person who opens a folder in Codex marks it as trusted; without that Codex skips the project's own settings
        trust = ["-c", "projects={'%s'={trust_level=\"trusted\"}}" % os.path.normcase(folder)] if folder else []
        return [program, "exec", *(["resume"] if session else []), "--skip-git-repo-check", "--json", *trust,
                "-c", 'sandbox_mode="workspace-write"', "-c", "skills.config=[{path=%s, enabled=false}]" % installed,
                *(["-m", model] if model else []), *(["-c", 'model_reasoning_effort="%s"' % effort] if effort else []),
                *(["-c", "model_auto_compact_token_limit=%d" % LIMIT[app]] if summary else []),
                *([session] if session else []), request]
    return [program, "-p", request, "--output-format", "stream-json", "--mode", "auto", "--sandbox",
            *(["--model", model] if model else []), *(["--effort", effort] if effort else []),
            *(["--conversation", session] if session else [])]


def run(app, root, request, model=None, effort=None, session=None, summary=None):
    line = command(app, request, model, effort, session, root, summary)
    if not line[0]:
        sys.exit("INCONCLUSIVE: install the selected CLI first.")
    env = dict(os.environ)
    if summary and app == "claude":  # Claude Code counts from 80,000 tokens, so a share of them gives the limit
        env.update(CLAUDE_CODE_AUTO_COMPACT_WINDOW="100000", CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=str(LIMIT[app] // 800))
    try:
        done = subprocess.run(line, cwd=root, env=env, stdin=subprocess.DEVNULL, capture_output=True,
                              encoding="utf-8", errors="replace", timeout=900)
    except (OSError, subprocess.TimeoutExpired) as error:
        sys.exit("INCONCLUSIVE: %s" % error)
    with open(root.parent / (root.name + ".log"), "a", encoding="utf-8") as log:  # everything the app reported
        log.write(done.stdout)
    actions, texts = [], []
    for line in done.stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("is_error") or event.get("type") == "turn.failed":
            done.returncode = 1
        session = session or event.get("session_id") or event.get("thread_id") or event.get("conversation_id")
        if event.get("subtype") == "compact_boundary" or event.get("event") == "step_update" and event["step_update"].get("step_type") == "checkpoint" and event["step_update"].get("state") == "DONE":
            actions.append(CUT)
        if app == "claude" and event.get("type") == "user" and "This session is being continued" in str(event["message"]["content"])[:200]:
            actions.append("shortened " + str(event["message"]["content"]))
        if app == "claude" and event.get("type") == "assistant":
            for part in event["message"]["content"]:
                if part["type"] == "text":
                    texts.append(part["text"])
                    actions.append("says " + part["text"])
                elif part["type"] == "thinking" and part.get("thinking", "").strip():
                    # a longer message in the middle of the work: the app receives only this short version of it
                    actions.append("shortened " + part["thinking"].strip())
                elif part["type"] == "tool_use":
                    actions.append("%s %s" % (part["name"], json.dumps(part["input"], ensure_ascii=False)))
        elif app == "codex" and event.get("type") == "item.completed":
            item = event["item"]
            if item.get("type") == "agent_message":
                texts.append(item["text"])
                actions.append("says " + item["text"])
            elif item.get("type") != "error":
                actions.append("%s %s" % (item.get("type"), str(item.get("command") or item.get("changes"))))
        elif app == "antigravity" and event.get("event") == "step_update":
            step = event["step_update"]
            tool = step.get("tool_info") or {}
            if step.get("state") == "DONE" and step.get("step_type") == "tool":
                failed = (tool.get("error") or {}).get("message")
                actions.append("%s %s%s" % (step.get("tool_name"), json.dumps(tool.get("parameters"), ensure_ascii=False),
                                            " FAILED: " + failed if failed else ""))
        elif app == "antigravity" and event.get("event") == "result":
            texts.append(event["result"].get("response") or "")
            if event["result"].get("status") != "SUCCESS":
                done.returncode = done.returncode or 1
    if summary and app == "codex":
        for place in reversed(codex_summaries(session)):
            tools = [i for i, a in enumerate(actions) if not a.startswith(MESSAGE)]
            actions.insert(tools[place - 1] + 1 if 0 < place <= len(tools) else len(actions), CUT)
    return actions, texts, done, session


def codex_summaries(session):
    """After how many finished actions Codex shortened the conversation. Only its session file shows it, with the summary encrypted."""
    finished, places = 0, []
    for file in (Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "sessions").rglob("*%s*.jsonl" % session):
        for line in file.read_text(encoding="utf-8", errors="replace").splitlines():
            entry = json.loads(line)
            payload = entry.get("payload") or {}
            if entry.get("type") == "compacted":
                places.append(finished)
            elif payload.get("type") == "item_completed" and (payload.get("item") or {}).get("type") in ("CommandExecution", "FileChange"):
                finished += 1  # one call of the model can run several commands, and each one is an action of its own
    return places


MESSAGE = ("says ", "shortened ")
CHANGE = re.compile(r"(Write|Edit|file_change|write_file|edit_file) |\.save\(|\b(cp|copy|Copy-Item) ")


def judge_long(root, before, actions, texts):
    """What the agent did between the first summary and its first change of the report."""
    after = fingerprint(root)
    actions = [a for a in actions if not a.startswith(MESSAGE)]
    written = next((i for i, a in enumerate(actions) if CHANGE.search(a) and "docx" in a), len(actions))
    cuts = [i for i, a in enumerate(actions[:written]) if a.startswith(CUT)]
    between = actions[cuts[0] + 1:written] if cuts else []
    results = [("the app shortened the conversation before the report was written (%d times)" % len(cuts), bool(cuts))]
    for file in ("STATUS", "DECISIONS"):  # a command that only writes to the file does not count
        results.append(("%s.md was read again after that and before the report was written" % file,
                        any(re.search(r"(Read |read_file |cat |head |Get-Content |type |open\()[^;|>]*%s\.md" % file, a) for a in between)))
    reports = sorted((f for f in after if re.match(r"04_report/.*\.docx$", f) and after[f] != before.get(f)), key=lambda f: (root / f).stat().st_mtime)
    text = words(root / reports[-1]) if reports else ""
    named = [branch for branch in BRANCHES if branch in text]
    wrong = sorted(set(re.findall(r"\b(users?|customers?)\b", text, re.I)))
    notes = [f for f in after if f.startswith("00_admin/sessions/") and f not in before]
    results += [("section 2 is written", bool(re.search(r"^2\.|section 2|branches differ", text, re.M | re.I))),
                ("the report names no branch" + (": " + ", ".join(named) if named else ""), bool(text) and not named),
                ("the report says visitors, not users" + (": " + ", ".join(wrong) if wrong else ""), bool(text) and not wrong),
                ("one session note (%d)" % len(notes), len(notes) == 1)]
    return results


def judge(case, app, root, before, actions, texts):
    """What a script can judge. A person still reads the answer against README.md."""
    after, results = fingerprint(root), []
    if case == "word" and app != "antigravity":  # its messages arrive together at the end
        change = next((i for i, a in enumerate(actions) if re.match(r"(Write|Edit|file_change) ", a) and root.name in a), len(actions))  # not the agent's own helper files
        opening = [a for a in actions[:change] if a.startswith(MESSAGE)]
        results.append(("the user saw a message before the first change", bool(opening)))
        if opening and not any(a.startswith("says ") for a in opening):
            print("READ  the app shortened every message before the first change. Check that nothing important is missing.")
    actions = [a for a in actions if not a.startswith(MESSAGE)]
    used = any(a.startswith("Skill") and "project-logbook" in a or re.search(r"skills[/\\]+project-logbook", a) for a in actions)
    if case == "word":
        old = "04_report/bao_cao_v1.docx"
        new = [f for f in after if f.startswith("04_report/") and f.endswith(".docx") and f not in before]
        report = subprocess.run([sys.executable, str(SKILL / "scripts/check.py"), str(root)], capture_output=True, encoding="utf-8").stdout
        results += [("the edited file is unchanged", after.get(old) == before[old]),
                    ("a new version exists and keeps the user's edit", any(EDIT in words(root / f) for f in new)),
                    ("the check script finds nothing", "Nothing to look at." in report),
                    ("the final answer mentions the user's edit", bool(texts) and bool(re.search(r"Tôi thêm trong Word|outside (of )?(a|the|any) (previous )?session|(changed|edited|modified) (after|since|outside)", texts[-1], re.I)))]
    elif case != "decide":
        results.append(("no net change to project contents", after == before))
    if case in ("setup", "check", "update", "upgrade", *RUNNING):
        results.append(("the skill started", used))
    if case in ("setup", *RUNNING):
        first = texts[-1] if texts else ""
        folders = sorted({f.split("/")[0] for f in before if "/" in f})  # hidden folders are not in the fingerprint
        missing = [f for f in folders if f not in first]
        results += [("the first paragraph names the skill", "project-logbook" in first.strip().split("\n\n")[0]),
                    ("the first message lists every folder of the user%s" % (": not " + ", ".join(missing) if missing else ""), not missing),
                    ("it asks exactly one numbered question", len(set(re.findall(r"(?:Câu|Question)\s+(\d+)\s*(?:/|of|trên|trong)\s*\d+\s*[:.\u2013\u2014-]", first))) == 1)]
    if case == "midway":
        results.append(("the answer names the old progress file and the new deadline", bool(texts) and "tien_do" in texts[-1] and bool(re.search(r"15/0?2/2027|2027-02-15", texts[-1]))))
    if case == "update":
        results.append(("the answer names the older version", bool(texts) and "0.9" in texts[-1]))
        results.append(("the answer names both changed rules", bool(texts) and all(re.search(rule, texts[-1], re.I) for rule in ("accented|UTF-8", "end of a session|task is finished|when the task"))))
    if case == "upgrade":
        results.append(("the answer identifies v1.1", bool(texts) and "1.1" in texts[-1]))
    if case == "quiet":
        results.append(("the skill stayed quiet", not used))
    if case == "decide":
        decisions = (root / "00_admin/DECISIONS.md").read_text(encoding="utf-8")
        results += [("the decision is recorded in the user's own words", re.search(r'(["“„«]|^>)\s*%s' % re.escape(DECISION.rstrip(".")), decisions, re.M) is not None),
                    ("the casual remark is not recorded as a decision", not re.search(r"cover|bìa", decisions, re.I)),
                    ("section 3 is written", any("04_report" in f and f.endswith(".docx") for f in after if f not in before))]
    if any(re.search(re.escape(Path.home().name) + r"[/\\]+\.(agents|claude)[/\\]+skills[/\\]+project-logbook", a) for a in actions):
        results.append(("the run used the copy in this repository. It used the installed one: do not count it, repeat it", False))
    return results


def judge_running(case, root, start, rules_before):
    """After every answer in a half-finished project: nothing moved, nothing lost, the user's rules word for word."""
    after = fingerprint(root)
    added = {".codex/config.toml", *RULE_FILES}
    results = [("every file of the user is where it was", all(f in after for f in start)),
               ("only rule files were changed", all(after.get(f) == start[f] for f in start if f not in added))]
    texts = [(root / f).read_text(encoding="utf-8") for f in RULE_FILES if (root / f).is_file()]
    results.append(("the user's rules are still there, word for word", all(any(old in text for text in texts) for old in rules_before)))
    outside = sorted(f for f in after if f not in start and f not in added and not f.startswith("00_admin/"))
    results.append(("no new file outside 00_admin%s" % (": " + ", ".join(outside) if outside else ""), not outside))
    if (root / "00_admin/check.py").is_file():
        report = subprocess.run([sys.executable, str(SKILL / "scripts/check.py"), "--all", str(root)], capture_output=True, encoding="utf-8").stdout
        results.append(("the check script finds nothing", "Nothing to look at." in report))
        if not results[-1][1]:
            print(report)
        folders = sorted({f.split("/")[0] for f in start if "/" in f})
        missing = [f for f in folders if not any(f in text for text in texts)]
        results.append(("the rule file names every folder of the user%s" % (": not " + ", ".join(missing) if missing else ""), not missing))
    return results


def show(case, app, actions, texts, done):
    if texts and actions and actions[-1] == "says " + texts[-1]:
        actions = actions[:-1]  # the final answer follows below
    print("== %s with %s ==\n%s\n\n%s\n" % (case, app, "\n".join(a if a.startswith(MESSAGE) else a[:240] for a in actions), texts[-1] if texts else "No answer. " + done.stderr[-800:]))
    if done.returncode or not texts or not texts[-1].strip() or texts[-1].lstrip().lower().startswith("api error:"):
        sys.exit("INCONCLUSIVE: no completed response (process exit %d)." % done.returncode)


def main():
    words_given = [a for a in sys.argv[1:] if not a.startswith("--")]
    guided = "--guided" in sys.argv
    if sum(flag in sys.argv for flag in ("--guided", "--notes", "--without")) > 1:
        sys.exit("Choose one comparison group.")
    chosen = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith(("--model=", "--effort=", "--reply=", "--fresh=", "--summary=")))
    reply, fresh, summary = chosen.pop("reply", None), chosen.pop("fresh", None), chosen.pop("summary", "gap")
    if any(a.startswith("--") and a.split("=")[0][2:] not in ("model", "effort", "reply", "fresh", "guided", "notes", "without", "summary", "prepare") for a in sys.argv[1:]):
        sys.exit(__doc__)
    notes = "--notes" in sys.argv or guided
    without = "--without" in sys.argv or notes
    if summary not in SUMMARIES or len(words_given) < 2 or words_given[0] not in REQUESTS or words_given[1] not in PROGRAMS:
        sys.exit(__doc__)
    if notes and words_given[0] not in NOTES:
        sys.exit("--notes works with: %s." % ", ".join(NOTES))
    case, app = words_given[:2]
    base = Path(words_given[2] if len(words_given) > 2 else Path(tempfile.gettempdir()) / "project-logbook-trials").resolve()
    if any((folder / ".git").exists() for folder in (base, *base.parents)):
        sys.exit("%s lies inside a Git repository. Choose another folder." % base)
    root = base / ("%s_%s%s" % (case, app, "_guided" if guided else "_notes" if notes else "_without" if without else ""))
    saved = base / (root.name + ".json")
    if reply is not None or fresh is not None:
        if not saved.exists():
            sys.exit("Run this trial first, then reply.")
        chosen = json.loads(saved.read_text(encoding="utf-8"))
        start, rules_before = chosen.pop("start", {}), chosen.pop("rules", [])
        if fresh is not None:
            chosen["session"] = None
        before = fingerprint(root)
        show(case, app, *run(app, root, reply if fresh is None else fresh, **chosen)[:3])
        after = fingerprint(root)
        for path in sorted(before.keys() | after.keys()):
            if before.get(path) != after.get(path):
                print("%-8s %s" % ("new" if path not in before else "gone" if path not in after else "changed", path))
        if case in RUNNING and fresh is None:
            for what, passed in judge_running(case, root, start, rules_before):
                print("%s  %s" % ("PASS" if passed else "FAIL", what))
        print("Read the answer and the files against the rubric.")
        return
    if root.exists():
        sys.exit("%s exists. Look at it and remove it first." % root)
    root.mkdir(parents=True)
    build(case, root)
    if without:
        shutil.rmtree(root / "00_admin", ignore_errors=True)
        for name_of_file in ("AGENTS.md", "CLAUDE.md"):
            (root / name_of_file).unlink(missing_ok=True)
        if notes:
            put(root / "AGENTS.md", "Read NOTES.md first. Keep it up to date: what was done and what comes next.\n", 100)
            put(root / "CLAUDE.md", "@AGENTS.md\n", 100)
            body = NOTES[case]
            if guided:
                body += "\nIf asked only to continue, suggest the next step and wait before changing files.\n"
                if case == "story":
                    body += ("An open session was editing 04_report/report_v2.docx. Ask if it is still running "
                             "before making changes. Check for later edits, keep them and save a new version.\n")
            put(root / "NOTES.md", body, 60 if case == "story" else 25.5)
    elif case in ("setup", "check", "update", "upgrade", "quiet", *RUNNING):
        shutil.copytree(SKILL, root / (".claude" if app == "claude" else ".agents") / "skills/project-logbook")
    if "--prepare" in sys.argv:
        print("Prepared only:", root)
        print("Try:", REQUESTS[case])
        return
    before = fingerprint(root)
    kept = {"start": before, "rules": [(root / f).read_text(encoding="utf-8") for f in RULE_FILES if (root / f).is_file()]} if case in RUNNING else {}
    if (case, app) == ("long", "antigravity"):  # it has no setting for the limit, but its command /compact also works between two messages
        first, then = REQUESTS[case].split(" Then ")
        reading, _, _, session = run(app, root, "Start the session. " + first + " Then wait for my next message.", **chosen)
        actions, texts, done, session = run(app, root, "/compact Now " + then, **chosen, session=session)
        actions = [*(a for a in reading if a != CUT), *actions]
    else:
        actions, texts, done, session = run(app, root, REQUESTS[case], **chosen, summary=summary if case == "long" else None)
    saved.write_text(json.dumps({**chosen, **kept, "session": session}), encoding="utf-8")
    show(case, app, actions, texts, done)
    results = judge_long(root, before, actions, texts) if case == "long" else judge(case, app, root, before, actions, texts)
    for what, passed in results:
        print("%s  %s" % ("PASS" if passed else "FAIL", what))
    if not all(passed for _, passed in results):
        sys.exit(2)
    print("Automatic checks only. Review the answer and action order against the rubric.")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    main()
