"""Run with: python -m unittest discover tests"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
import runpy
from unittest.mock import patch
import zipfile
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "skills/project-logbook"
SCRIPT = SKILL / "scripts/check.py"
VERSION = re.search(r'^VERSION = "(.+?)"', SCRIPT.read_text(encoding="utf-8"), re.M).group(1)
MARKER = runpy.run_path(str(SCRIPT))["MARKER"]
NOTE = "2026-01-05_0900_first-draft.md"


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp()).resolve() / "Dự án thử"
        admin = self.root / "00_admin"
        (admin / "sessions").mkdir(parents=True)
        (self.root / "01_report").mkdir()
        draft = self.root / "01_report/draft_1.docx"
        with zipfile.ZipFile(draft, "w") as package:
            package.writestr("word/document.xml", "<p>Draft</p>")
        os.utime(draft, (time.time() - 3600,) * 2)
        self.write("AGENTS.md", "# P\nCheck skips: none\nLogbook version: %s\n" % VERSION, age=3600)
        shutil.copy(SKILL / "assets/CLAUDE.md", self.root / "CLAUDE.md")
        shutil.copy(SCRIPT, admin / "check.py")
        self.write("00_admin/DECISIONS.md", "# Decisions\n")
        self.write("00_admin/STATUS.md", "Latest session note: sessions/%s\n| Report | `01_report/draft_1.docx` |\n" % NOTE)
        self.write("00_admin/sessions/_template.md", "Status: open\n")
        self.write("00_admin/sessions/" + NOTE, "# T\n\nStatus: closed\n", age=1800)

    def tearDown(self):
        shutil.rmtree(self.root.parent)

    def write(self, name, text, age=0):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        os.utime(path, (time.time() - age,) * 2)

    def check(self, *args, script=None, cwd=None):
        command = [sys.executable, str(script or self.root / "00_admin/check.py"), *args]
        done = subprocess.run(command, capture_output=True, encoding="utf-8", cwd=cwd or self.root)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout

    def test_healthy_project_has_nothing_to_look_at(self):
        self.assertIn("Nothing to look at.", self.check())

    def test_works_from_another_folder_and_from_the_skill(self):
        self.assertIn("Nothing to look at.", self.check(cwd=self.root.parent))
        self.assertIn("Nothing to look at.", self.check(str(self.root), script=SCRIPT, cwd=self.root.parent))

    def test_open_note(self):
        self.write("00_admin/sessions/" + NOTE, "- **Status:** open\n", age=1800)
        self.assertIn("is open", self.check())

    def test_damaged_accents(self):
        text = "# Quyết định\n\nBáo cáo tiếng Việt, «cá» và «lá», ĐÃ DUYỆT Ở HÀ NỘI, Â, ÃO.\n"
        self.write("00_admin/DECISIONS.md", text)
        self.assertIn("Nothing to look at.", self.check())
        self.write("00_admin/DECISIONS.md", text.encode("utf-8").decode("cp1252", errors="replace"))
        self.assertIn("Damaged accented letters in: 00_admin/DECISIONS.md", self.check())

    def test_question_marks_in_a_word_file(self):
        def word(text):
            with zipfile.ZipFile(self.root / "01_report/draft_1.docx", "w") as package:
                package.writestr("word/document.xml", "<w:p><w:r><w:t>%s</w:t></w:r></w:p>" % text)
            os.utime(self.root / "01_report/draft_1.docx", (time.time() - 3600,) * 2)

        text = "Hạn chế của dữ liệu là gì? Mẫu được chọn ngẫu nhiên. https://a.vn/x?y=1 https://a.vn/x?z=1 https://a.vn/x?t=1"
        word(text)
        self.assertIn("Nothing to look at.", self.check())
        word(text.encode("ascii", errors="replace").decode("ascii"))
        self.assertIn("Damaged accented letters in: 01_report/draft_1.docx", self.check())

    def test_correct_text_that_looks_unusual(self):
        texts = (
            "«está» «será» «mamá» “café” «là» «đã» „Spaß“ “TÊN XÃ” “MÃ” “BÃ” «XÃ» «ESPAÑA» 25 °C\n",
            "你好吗?我很好 你去吗?不去 是吗?好的\n",
            "/search?q=a /items?page=2 www.a.vn/x?y=1 ![a](x.png?raw=true) ![b](y.png?raw=true)\n",
            "`colou?r` `favou?r` `labou?r`\n\n```\na?b c?d e?f\n```\n",
            "ĐÃ\u00a0DUYỆT, ĐÃ\u00a0GỬI, ĐÃ\u00a0NỘP – XÃ… – MÃ…\n",
            "Là gì? Vì sao? Really?Yes. What?No. Why?Because.\n",
        )
        for text in texts:
            self.write("01_report/notes.md", text, age=3600)
            self.assertIn("Nothing to look at.", self.check(), text)

    def test_damaged_letters_in_other_languages(self):
        languages = {
            "Russian": "Решение принято: отчёт готов, данные проверены, срок не меняется.",
            "Greek": "Η απόφαση ισχύει και η έκθεση είναι έτοιμη για τον διευθυντή.",
            "Chinese": "报告已经完成,数据已经检查,期限不变。请阅读状态文件。",
            "French": "Décision arrêtée : le rapport été révisé, les données vérifiées, « échéance » inchangée.",
        }
        for language, text in languages.items():
            self.write("01_report/notes.md", text, age=3600)
            self.assertIn("Nothing to look at.", self.check(), language)
            self.write("01_report/notes.md", text.encode("utf-8").decode("cp1252", errors="replace"), age=3600)
            self.assertIn("Damaged accented letters in: 01_report/notes.md", self.check(), language)
        self.write("01_report/notes.md", languages["Russian"].encode("ascii", errors="replace").decode("ascii"), age=3600)
        self.assertIn("Damaged accented letters in: 01_report/notes.md", self.check())
        (self.root / "00_admin/DECISIONS.md").write_text("# Decisions\n", encoding="utf-16")
        self.assertIn("00_admin/DECISIONS.md", self.check())

    def test_damaged_word_file_does_not_stop_the_check(self):
        path = self.root / "01_report/draft_1.docx"
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as package:
            package.writestr("word/document.xml", "<w:p><w:t>%s</w:t></w:p>" % " ".join(map(str, range(5000))))
        whole = path.read_bytes()
        for place in range(60, len(whole) - 200, len(whole) // 40):
            path.write_bytes(whole[:place] + bytes([whole[place] ^ 0xFF]) + whole[place + 1:])
            os.utime(path, (time.time() - 3600,) * 2)
            self.assertIn("Checked:", self.check())

    def test_empty_record(self):
        self.write("00_admin/STATUS.md", "")
        self.assertIn("00_admin/STATUS.md is empty or cannot be opened", self.check())

    def test_templates_that_were_never_filled_in(self):
        for name in ("AGENTS.md", "STATUS.md", "DECISIONS.md"):
            self.write(name if name == "AGENTS.md" else "00_admin/" + name, (SKILL / "assets" / name).read_text(encoding="utf-8"), age=3600)
        out = self.check()
        for name in ("AGENTS.md", "00_admin/STATUS.md", "00_admin/DECISIONS.md"):
            self.assertIn(name + " still holds text from the template", out)

    def test_status_names_a_note_that_is_gone(self):
        (self.root / "00_admin/sessions" / NOTE).unlink()
        self.assertIn("but the newest one is missing", self.check())

    def test_other_ways_to_write_a_label(self):
        self.write("00_admin/sessions/" + NOTE, "**Status**: closed\n", age=1800)
        self.write("00_admin/STATUS.md", "**Latest session note**: [first draft](sessions/%s)\n" % NOTE)
        self.assertIn("Nothing to look at.", self.check())

    def test_version(self):
        for line, expected in (("Logbook version: 0.9", "bring the project up to date"), ("Logbook version: 99.0", "This copy of the script is older"), ("", "has no line 'Logbook version")):
            self.write("AGENTS.md", "# P\n%s\n" % line, age=3600)
            self.assertIn(expected, self.check())

    def test_the_version_is_the_same_everywhere(self):
        self.assertIn("\nLogbook version: %s\n" % VERSION, (SKILL / "assets/AGENTS.md").read_text(encoding="utf-8"))
        newest = re.search(r"^## (\S+)", (SKILL / "CHANGELOG.md").read_text(encoding="utf-8"), re.M).group(1)
        self.assertEqual(".".join(newest.split(".")[:2]), VERSION)  # 1.3.1 changes the skill, not a project's rules

    def test_note_without_status(self):
        self.write("00_admin/sessions/" + NOTE, "# T\n", age=1800)
        self.assertIn("without a clear Status line", self.check())

    def test_status_names_an_older_note(self):
        self.write("00_admin/sessions/2026-01-06_0900_second.md", "Status: closed\n", age=1700)
        self.assertIn("the newest one is 2026-01-06_0900_second.md", self.check())

    def test_file_changed_after_the_note(self):
        self.write("01_report/draft_1.docx", "edited in Word", age=600)
        self.assertIn("1 file(s) changed after the latest session note was saved. Compare contents before using these files.\n   - 01_report/draft_1.docx (", self.check())

    def test_skipped_folder_is_not_scanned(self):
        self.write("AGENTS.md", "Check skips: `02_raw/`, 03_big, ./04_data/large, 04_data\\old\nLogbook version: %s\n" % VERSION, age=3600)
        for name in ("02_raw", "03_big", "04_data/large", "04_data/old", "05_code/node_modules", "05_code/python"):
            self.write(name + "/a.csv", "x")
        self.write("05_code/python/pyvenv.cfg", "x")
        self.assertIn("Nothing to look at.", self.check())
        self.write("04_data/env/a.csv", "x")
        self.assertIn("04_data/env/a.csv", self.check())

    def test_linked_folder_is_named_and_not_followed(self):
        try:
            if os.name == "nt":
                subprocess.run(["cmd", "/c", "mklink", "/J", str(self.root / "loop"), str(self.root)], check=True, capture_output=True)
            else:
                (self.root / "loop").symlink_to(self.root, target_is_directory=True)
        except (OSError, subprocess.CalledProcessError):
            self.skipTest("this computer does not allow links")
        self.write("01_report/draft_1.docx", "edited in Word", age=600)
        out = self.check()
        os.rmdir(self.root / "loop") if os.name == "nt" else (self.root / "loop").unlink()
        self.assertIn("1 file(s) changed", out)
        self.assertIn("Not scanned, because it is a link", out)

    def test_impossible_dates(self):
        self.write("01_report/draft_1.docx", "x", age=-40_000_000_000)
        self.assertIn("1 file(s) changed", self.check())
        self.write("00_admin/sessions/" + NOTE, "Status: closed\n", age=-400_000)
        self.assertIn("which is in the future", self.check())

    def test_second_copies(self):
        self.write("01_report/draft (Ann's conflicted copy 2026-01-05).docx", "x", age=3600)
        self.write("00_admin/STATUS (1).md", "x", age=3600)
        self.write("01_report/draft_1-DESKTOP-AB12CD3.docx", "x", age=3600)
        self.write("AGENTS-LAPTOP.md", "x", age=3600)
        for name in ("conflict_survey.csv", "land case conflicts.md", "draft_1-final.docx", "agents_of_change.md"):
            self.write("01_report/" + name, "x", age=3600)
        out = self.check()
        self.assertIn("4 file(s) look like second copies", out)
        self.assertIn("AB12CD3", out)
        self.assertIn("AGENTS-LAPTOP.md", out)
        self.assertIn("conflicted copy 2026-01-05", out)
        self.assertIn("STATUS (1).md", out)

    def test_oversized_record(self):
        self.write("00_admin/STATUS.md", "Latest session note: sessions/%s\n" % NOTE + "x" * 5000)
        self.assertIn("00_admin/STATUS.md has 5061 characters and the limit is 4000", self.check())

    def test_size_is_the_same_in_every_alphabet(self):
        self.write("00_admin/DECISIONS.md", "Решение " * 1400)
        self.assertIn("Nothing to look at.", self.check())

    def test_missing_file_named_in_status(self):
        (self.root / "01_report/draft_1.docx").unlink()
        self.assertIn("`01_report/draft_1.docx`, which does not exist", self.check())

    def test_planned_folder_named_in_status(self):
        self.write("AGENTS.md", "# P\n| Folder | Content |\n|---|---|\n| `02_datos` | Data |\n| `03_analisis/` | Code |\n"
                                "Check skips: none\nLogbook version: %s\n" % VERSION, age=3600)
        status = "Latest session note: sessions/%s\nSave the first file in `02_datos/` or `03_analisis/`.\n" % NOTE
        self.write("00_admin/STATUS.md", status)
        self.assertIn("Nothing to look at.", self.check())
        self.write("00_admin/STATUS.md", status + "Read `02_datos/survey.csv` and `04_typo/`.\n")
        out = self.check()
        self.assertIn("2 thing(s) to look at", out)
        self.assertIn("`02_datos/survey.csv`, which does not exist", out)
        self.assertIn("`04_typo/`, which does not exist", out)

    def test_slashes_that_are_not_paths(self):
        self.write("00_admin/STATUS.md", "Latest session note: sessions/%s\nDue `30/06/2027`, `n/a`, run `python 00_admin/check.py`.\n" % NOTE)
        self.assertIn("Nothing to look at.", self.check())

    def test_claude_file_with_its_own_rules(self):
        self.write("CLAUDE.md", "@AGENTS.md\nAlways use R.\n", age=3600)
        self.assertIn("holds more than the line", self.check())

    def test_claude_file_in_a_folder_above(self):
        (self.root / "CLAUDE.md").unlink()
        (self.root.parent / "CLAUDE.md").write_text("other", encoding="utf-8")
        self.assertIn("hides this project's AGENTS.md", self.check())

    def test_project_that_was_never_set_up(self):
        self.write("AGENTS.md", "# Ordinary project", age=3600)
        shutil.rmtree(self.root / "00_admin")
        out = self.check(str(self.root), script=SCRIPT)
        self.assertIn("Missing: 00_admin/STATUS.md, 00_admin/DECISIONS.md, 00_admin/sessions.", out)

    def test_it_changes_nothing(self):
        def state():
            return {p: (p.stat().st_mtime, p.read_bytes()) for p in self.root.rglob("*") if p.is_file()}
        before = state()
        self.check()
        self.assertEqual(before, state())


    def test_exact_unique_status(self):
        for status in ["closedish", "closed\nStatus: open", "open\nStatus: closed"]:
            with self.subTest(status=status):
                self.write("00_admin/sessions/" + NOTE, "Status: " + status, age=1800)
                self.assertIn("without a clear Status", self.check())

    def test_required_components(self):
        for name in ["00_admin/check.py", "00_admin/sessions/_template.md", "CLAUDE.md"]:
            (self.root / name).unlink()
        out = self.check(str(self.root), script=SCRIPT)
        for name in ["check.py", "_template.md", "CLAUDE.md"]:
            with self.subTest(name=name):
                self.assertIn(name, out)

    def test_bad_references(self):
        self.write("00_admin/STATUS.md", "Latest session note: wrong/%s\n" % NOTE +
                   r"Read `01_report\gone.docx` and `{path}`.")
        out = self.check()
        for issue in ("wrong/", "gone.docx", "{path}"):
            with self.subTest(issue=issue):
                self.assertIn(issue, out)

    def test_touched_old_note_does_not_mask_recent_edit(self):
        self.write("00_admin/sessions/2026-01-01_1234_old.md", "Status: closed", age=1)
        self.write("01_report/edited.txt", "edit", age=500)
        self.assertIn("edited.txt", self.check())

    def test_recent_edit_and_complete_list(self):
        for i in range(12):
            self.write("01_report/change%d.txt" % i, "edit", age=1770)
        self.assertIn("Possible", self.check())
        out = self.check("--all")
        for i in range(12):
            self.assertIn("change%d.txt" % i, out)

    def test_long_list_of_changed_files(self):
        for i in range(30):
            self.write("01_report/a%02d.txt" % i, "edit", age=600 + i)
        out = self.check("--all")
        self.assertEqual(out.count("\n   - 01_report/a"), 30)
        self.assertNotIn("--files", out)
        for i in range(1200):
            self.write("02_data/%s/s%d/file%d.csv" % ("ab"[i % 2], i % 7, i), "1", age=300 + i % 50)
        self.write("00_admin/check.py", 'VERSION = "1.0"')
        out = self.check("--all", str(self.root), script=SCRIPT)
        self.assertLess(len(out), 2500)
        self.assertIn("1230 file(s) changed", out)
        self.assertIn("02_data/a: 600 file(s), the newest is s", out)
        self.assertIn("01_report: 30 file(s), the newest is a00.txt", out)
        self.assertLess(out.index("checker version"), out.index("1230 file(s) changed"))  # the list comes last
        every = self.check("--files", str(self.root), script=SCRIPT)
        for i in range(1200):
            self.assertIn("/file%d.csv (" % i, every)

    def test_changed_files_in_many_folders(self):
        for i in range(60):
            self.write("02_data/f%02d/x.csv" % i, "1", age=300)
        self.write("top.txt", "edit", age=300)
        out = self.check()
        self.assertEqual(out.count(" file(s), the newest is "), 20)
        self.assertIn("41 more folders: 41 file(s)", out)

    def test_older_note_over_limit(self):
        for i in range(4):
            self.write("00_admin/sessions/2026-01-0%d_0800_earlier.md" % (i+1),
                       "Status: closed\n" + ("x" * 3100 if not i else ""), age=2000)
        self.assertIn("limit is 3000", self.check())

    def test_missing_notes_and_empty_template(self):
        (self.root / "00_admin/sessions" / NOTE).unlink()
        self.write("00_admin/STATUS.md", "# Status")
        self.write("00_admin/sessions/_template.md", "")
        out = self.check()
        self.assertIn("No session notes", out)
        self.assertIn("_template.md", out)

    def test_linked_file_is_skipped(self):
        try:
            (self.root / "link.md").symlink_to(self.root / "AGENTS.md")
        except OSError:
            self.skipTest("file links unavailable")
        self.assertIn("link.md", self.check())

    def test_unreadable_document(self):
        self.write("01_report/broken.docx", "not a zip", age=3600)
        self.assertIn("broken.docx", self.check())

    def test_scan_deadline(self):
        check = runpy.run_path(str(SCRIPT))["run"]
        with patch.dict(check.__globals__, SCAN_SECONDS=-1):
            self.assertIn("Not scanned", " ".join(check(self.root)[1]))

    def test_mismatched_project_checker(self):
        self.write("00_admin/check.py", 'VERSION = "1.0"')
        self.assertIn("checker version", self.check(str(self.root), script=SCRIPT))

    def test_duplicate_skips(self):
        self.write("AGENTS.md", "Check skips: 02_raw\nCheck skips: none\nLogbook version: " + VERSION)
        self.assertIn("Duplicate Check skips", self.check())

    def make_running(self, rules="# My rules\n\nUse {year} in file names.\n" + "- A rule of mine.\n" * 1000):
        """The layout of a project that was half finished when the logbook arrived."""
        part = "# P\n\nRead `00_admin/SESSIONS.md`.\n\n| `01_report` | Drafts |\n\n%s The user's own text follows. -->\n" % MARKER
        self.write("AGENTS.md", part + rules, age=3600)
        self.write("00_admin/SESSIONS.md", "# Sessions\nCheck skips: none\nLogbook version: %s\n" % VERSION, age=3600)
        self.write("00_admin/contracts/2025.txt", "x", age=3600)
        return part

    def test_running_project(self):
        self.make_running()
        self.assertIn("Nothing to look at.", self.check())  # long rules, braces and own files are the user's business
        self.write("00_admin/contracts/2025.txt", "edited", age=600)
        self.write("00_admin/STATUS (1).md", "x", age=3600)
        out = self.check()
        self.assertIn("1 file(s) changed after the latest session note was saved. Compare contents before using these files.\n   - 00_admin/contracts/2025.txt (", out)
        self.assertIn("1 file(s) look like second copies made by a sync program: 00_admin/STATUS (1).md", out)
        self.write("00_admin/SESSIONS.md", "Check skips: 00_admin/contracts\nLogbook version: 1.0\n", age=3600)
        out = self.check()
        self.assertNotIn("contracts", out)
        self.assertIn("SESSIONS.md follows logbook version 1.0", out)
        (self.root / "00_admin/SESSIONS.md").unlink()
        self.assertIn("Missing: 00_admin/SESSIONS.md", self.check())

    def test_running_project_with_a_placeholder_left(self):
        part = self.make_running()
        self.write("AGENTS.md", "- **Goal:** {one or two sentences}\n" + part, age=3600)
        self.assertIn("AGENTS.md still holds text from the template: {one or two sentences}", self.check())
        self.write("AGENTS.md", "# My rules\n", age=3600)
        self.assertIn("AGENTS.md has lost the line", self.check())

    def test_claude_file_in_a_running_project(self):
        part = self.make_running()
        for text in ("@AGENTS.md\n", "@AGENTS.md\n\nUse plan mode.\n", part + "# Other rules\n"):
            self.write("CLAUDE.md", text, age=3600)
            self.assertIn("Nothing to look at.", self.check(), text)
        self.write("CLAUDE.md", part.replace("Drafts", "Reports") + "# Other rules\n", age=3600)
        self.assertIn("The logbook parts at the top of AGENTS.md and CLAUDE.md differ", self.check())
        self.write("CLAUDE.md", "# Other rules\n", age=3600)
        self.assertIn("CLAUDE.md does not lead Claude to the logbook", self.check())

    def test_rules_that_codex_does_not_load(self):
        self.make_running("Quy tắc.\n" * 4000)
        self.assertIn("Codex does not load all of it", self.check())
        for settings, enough in (("project_doc_max_bytes = 262144\n", True), ("model = \"x\"\nproject_doc_max_bytes=262_144 # long\n", True),
                                 ("project_doc_max_bytes = 40000\n", False), ("[tools]\nproject_doc_max_bytes = 262144\n", False)):
            self.write(".codex/config.toml", settings, age=3600)
            self.assertEqual("Nothing to look at." in self.check(), enough, settings)

    def test_note_disappears(self):
        check = runpy.run_path(str(SCRIPT))["check_files"]
        problems = []
        check(self.root, [self.root / "missing.md"], problems)
        self.assertIn("missing.md", " ".join(problems))


if __name__ == "__main__":
    unittest.main()
