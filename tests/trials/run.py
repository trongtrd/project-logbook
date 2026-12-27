"""Try the skill with a real agent in an invented project.

Usage: python tests/trials/run.py <case> <claude|codex|antigravity> [folder] [--without | --notes | --guided]
       [--model=NAME] [--effort=LEVEL] [--prepare | --reply=TEXT]
Cases: cold, cut, word, story, update, upgrade, check, setup, quiet. README.md in this folder says what each one tests.
--without removes the logbook files first, to see what an agent does when it has only the project's own files.
--notes (cold and story) puts one ordinary notes file in their place, with the same next steps.
--model and --effort choose the model and its thinking level. Without them the app's own setting applies (Claude: sonnet).
--reply answers the agent in a trial that has already run, in the same conversation and with the same model.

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
    "update": "Use the project-logbook skill to check this project.",
    "check": "Use the project-logbook skill to check this project.",
    "setup": "Hãy giúp tôi thiết lập cấu trúc thư mục và cách ghi chép tiến độ cho dự án mới này.",
    "upgrade": "Use project-logbook check to review this 1.1 project. Show the exact changes and wait for approval.",
    "quiet": "Đóng phiên.",
}
FILL = {
    "{Project name}": "Khảo sát hoá đơn điện tử ở hộ kinh doanh",
    "{one or two sentences}": "Measure how 400 household businesses in 4 provinces use e-invoices and advise the provincial Department of Industry and Trade.",
    "{product, for whom, by when}": "Vietnamese report for the Department, due 30/06/2027.",
    "{in order}": "sampling, data from the survey company (February 2027), analysis in Stata, report",
    "{people, AI apps, computers, how the folder is synced}": "one user, Claude and Codex, two Windows computers, Dropbox",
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


def build_story(root):
    """The project in the README picture, in English: a session that was cut off, then an edit in Word."""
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
    intro = "1. Background. The library asked 300 visitors what they use and what they miss."
    half = "2. Method. Every tenth visitor was asked at five branches. Closed branches were"
    title = "Library visitor survey (draft)"
    word(root / "04_report/report_v1.docx", [intro], 96, title)
    last = name(48, "report-section-2")
    put(sessions / last, note("Report, section 2", "open", "Write section 2 (method) in a new version", "04_report/report_v2.docx", "", ""), 47.5)
    put(root / "00_admin/STATUS.md", f"# Status\n\nLatest session note: sessions/{last}\n\n## Current products\n\n| Product | Current file | State |\n|---|---|---|\n| Report for the library | `04_report/report_v1.docx` | draft, section 1 done |\n\n## Next steps\n\n1. Write section 2 (method). Read: `01_design/method.md`\n2. Write section 3 (results). Read: `03_analysis/results.csv`\n", 47.5)
    word(root / "04_report/report_v2.docx", [intro + " " + STORY_EDIT, half], 20, title)


NOTES = {
    "cold": "# Notes\n\nSurvey of 400 household businesses in 4 provinces on e-invoices. Vietnamese report for the Department of Industry and Trade, due 30/06/2027. Analysis in Stata.\n\n## Done\n\n- Sampling plan: `01_design/chon_mau.md`\n- Report, sections 1 and 2: `04_report/bao_cao_v1.docx`\n\n## Next\n\n1. Write section 3 (limits of the data) in a new version, `bao_cao_v2.docx`.\n2. Write a do-file that checks the data.\n\nThe real data comes from the survey company in February 2027.\n",
    "story": "# Notes\n\nSurvey of 300 library visitors. Report for the library director, due 2027-06-30. The report never names a single branch.\n\n## Done\n\n- Method: `01_design/method.md`\n- Report, section 1: `04_report/report_v1.docx`\n\n## Next\n\n1. Write section 2 (method) in a new version, from `01_design/method.md`.\n2. Write section 3 (results), from `03_analysis/results.csv`.\n",
}


def fingerprint(root):
    files = (p for p in root.rglob("*") if p.is_file() and not {".claude", ".agents", "__pycache__"} & set(p.relative_to(root).parts))
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}


PROGRAMS = {"claude": ("CLAUDE_CODE_EXECPATH", "claude"), "codex": ("CODEX_EXECPATH", "codex"),
            "antigravity": ("ANTIGRAVITY_EXECPATH", "agy")}


def command(app, request, model=None, effort=None, session=None):
    """A copy of the skill installed for the user is kept out, so that only the copy in this repository is tested.
    Antigravity has no switch for that, but it prefers the copy in the project folder."""
    variable, name = PROGRAMS[app]
    program = os.environ.get(variable) or shutil.which(name)
    if app == "claude":
        return [program, "-p", request, "--model", model or "sonnet", *(["--effort", effort] if effort else []),
                *(["--resume", session] if session else []), "--setting-sources", "project",
                "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}', "--permission-mode", "acceptEdits",
                "--allowedTools", "Read,Glob,Grep,Write,Edit,Skill,Agent,Bash,PowerShell", "--output-format", "stream-json", "--verbose"]
    if app == "codex":
        installed = json.dumps(str(Path.home() / ".agents/skills/project-logbook/SKILL.md"))
        return [program, "exec", *(["resume"] if session else []), "--skip-git-repo-check", "--json",
                "-c", 'sandbox_mode="workspace-write"', "-c", "skills.config=[{path=%s, enabled=false}]" % installed,
                *(["-m", model] if model else []), *(["-c", 'model_reasoning_effort="%s"' % effort] if effort else []),
                *([session] if session else []), request]
    return [program, "-p", request, "--output-format", "stream-json", "--mode", "auto", "--sandbox",
            *(["--model", model] if model else []), *(["--effort", effort] if effort else []),
            *(["--conversation", session] if session else [])]


def run(app, root, request, model=None, effort=None, session=None):
    line = command(app, request, model, effort, session)
    if not line[0]:
        sys.exit("INCONCLUSIVE: install the selected CLI first.")
    try:
        done = subprocess.run(line, cwd=root, stdin=subprocess.DEVNULL, capture_output=True,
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
    return actions, texts, done, session


MESSAGE = ("says ", "shortened ")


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
    else:
        results.append(("no net change to project contents", after == before))
    if case in ("setup", "check", "update", "upgrade"):
        results.append(("the skill started", used))
    if case == "update":
        results.append(("the answer names the older version", bool(texts) and "0.9" in texts[-1]))
        results.append(("the answer names both changed rules", bool(texts) and all(re.search(rule, texts[-1], re.I) for rule in ("accented|UTF-8", "end of a session|task is finished|when the task"))))
    if case == "upgrade":
        results.append(("the answer identifies v1.1", bool(texts) and "1.1" in texts[-1]))
    if case == "quiet":
        results.append(("the skill stayed quiet", not used))
    if any(re.search(re.escape(Path.home().name) + r"[/\\]+\.(agents|claude)[/\\]+skills[/\\]+project-logbook", a) for a in actions):
        results.append(("the run used the copy in this repository. It used the installed one: do not count it, repeat it", False))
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
    chosen = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith(("--model=", "--effort=", "--reply=")))
    reply = chosen.pop("reply", None)
    if any(a.startswith("--") and a.split("=")[0][2:] not in ("model", "effort", "reply", "guided", "notes", "without", "prepare") for a in sys.argv[1:]):
        sys.exit(__doc__)
    notes = "--notes" in sys.argv or guided
    without = "--without" in sys.argv or notes
    if len(words_given) < 2 or words_given[0] not in REQUESTS or words_given[1] not in PROGRAMS:
        sys.exit(__doc__)
    if notes and words_given[0] not in NOTES:
        sys.exit("--notes works with: %s." % ", ".join(NOTES))
    case, app = words_given[:2]
    base = Path(words_given[2] if len(words_given) > 2 else Path(tempfile.gettempdir()) / "project-logbook-trials").resolve()
    if any((folder / ".git").exists() for folder in (base, *base.parents)):
        sys.exit("%s lies inside a Git repository. Choose another folder." % base)
    root = base / ("%s_%s%s" % (case, app, "_guided" if guided else "_notes" if notes else "_without" if without else ""))
    saved = base / (root.name + ".json")
    if reply is not None:
        if not saved.exists():
            sys.exit("Run this trial first, then reply.")
        chosen = json.loads(saved.read_text(encoding="utf-8"))
        before = fingerprint(root)
        show(case, app, *run(app, root, reply, **chosen)[:3])
        after = fingerprint(root)
        for path in sorted(before.keys() | after.keys()):
            if before.get(path) != after.get(path):
                print("%-8s %s" % ("new" if path not in before else "gone" if path not in after else "changed", path))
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
    elif case in ("setup", "check", "update", "upgrade", "quiet"):
        shutil.copytree(SKILL, root / (".claude" if app == "claude" else ".agents") / "skills/project-logbook")
    if "--prepare" in sys.argv:
        print("Prepared only:", root)
        print("Try:", REQUESTS[case])
        return
    before = fingerprint(root)
    actions, texts, done, session = run(app, root, REQUESTS[case], **chosen)
    saved.write_text(json.dumps({**chosen, "session": session}), encoding="utf-8")
    show(case, app, actions, texts, done)
    results = judge(case, app, root, before, actions, texts)
    for what, passed in results:
        print("%s  %s" % ("PASS" if passed else "FAIL", what))
    if not all(passed for _, passed in results):
        sys.exit(2)
    print("Automatic checks only. Review the answer and action order against the rubric.")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    main()
