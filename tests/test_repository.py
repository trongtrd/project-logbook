"""Cross-file checks and rehearsals. These tests never call an AI service."""
import re
import runpy
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/project-logbook"
EXAMPLE = ROOT / "examples/library-survey"
CHECK = runpy.run_path(str(SKILL / "scripts/check.py"))
VERSION = CHECK["VERSION"]


def read(path):
    return path.read_text(encoding="utf-8")


class RepositoryTests(unittest.TestCase):
    def test_images_match_generator(self):
        images = runpy.run_path(str(ROOT / "tools/draw_images.py"))["images"]
        for name, drawing in images():
            with self.subTest(name=name):
                svg = read(ROOT / "docs/images" / (name + ".svg"))
                ElementTree.fromstring(svg)
                self.assertEqual(svg, drawing.svg())

    def test_readme_parity(self):
        for page in ("README", "examples/industry-report", "examples/running-project"):
            folder = (ROOT / page).parent
            en, vi = (read(ROOT / (page + end)) for end in (".md", ".vi.md"))
            for pattern in [r"`([^`\n]+)`", r"https?://[^)\s]+", r"docs/images/[^\"]+\.svg"]:
                self.assertCountEqual(re.findall(pattern, en), re.findall(pattern, vi.replace("-vi-", "-en-")))
            for text in (en, vi):
                for target in re.findall(r"\]\(([^)]+)\)", text):
                    if not target.startswith(("#", "https:")):
                        self.assertTrue((folder / target.split("#")[0]).exists(), target)
                for path in re.findall(r'(?:src|srcset)="([^"]+)"', text):
                    self.assertTrue((folder / path).is_file(), path)

    def test_example_uses_current_rules(self):
        for a, b in [("scripts/check.py", "00_admin/check.py"),
                     ("assets/CLAUDE.md", "CLAUDE.md"),
                     ("assets/sessions/_template.md", "00_admin/sessions/_template.md")]:
            self.assertEqual(read(SKILL / a), read(EXAMPLE / b))
        heading = "## Accented letters on Windows"
        self.assertEqual(read(EXAMPLE / "AGENTS.md").split(heading)[1],
                         read(SKILL / "assets/AGENTS.md").split(heading)[1])

    def test_both_layouts_have_the_same_session_rules(self):
        first, last = "## Accented letters on Windows", "## Size limits"
        one, two = (read(SKILL / "assets" / name).split(first)[1].split(last)[0] for name in ("AGENTS.md", "SESSIONS.md"))
        self.assertEqual(one, two)
        self.assertIn("\nLogbook version: %s\n" % VERSION, read(SKILL / "assets/SESSIONS.md"))
        self.assertIn(CHECK["MARKER"], read(SKILL / "assets/START_HERE.md"))
        self.assertIn(CHECK["MARKER"], read(SKILL / "references/running-project.md"))

    def test_skill_names_files_that_exist(self):
        for page in ("SKILL.md", "references/running-project.md", "references/conversation.md", "references/conversation.vi.md"):
            for path in re.findall(r"`((?:assets|scripts|references)/[^`]+)`", read(SKILL / page)):
                self.assertTrue((SKILL / path).exists(), path)

    def test_model_conversations_match(self):
        en, vi = (read(SKILL / "references" / name) for name in ("conversation.md", "conversation.vi.md"))
        for number, total in ((1, 4), (2, 4), (3, 4), (4, 4), (1, 3), (2, 3)):
            self.assertEqual(en.count("**Question %d of %d:" % (number, total)), 1)
            self.assertEqual(vi.count("**Câu %d/%d:" % (number, total)), 1)
        self.assertEqual(en.count("**Why I ask:**"), vi.count("**Vì sao tôi hỏi:**"))
        for text in (en, vi):  # the first words the user reads name the skill
            first = next(line for line in text.splitlines() if line.startswith("> "))
            self.assertIn("`project-logbook`", first)

    def test_upgrade_rehearsal(self):
        for version in ("1.1", "1.2", "1.3"):
            with self.subTest(version=version):
                self.rehearse_upgrade(version)

    def rehearse_upgrade(self, version):
        # Simulate the approved edits, never claim this tests an agent's judgement.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "survey"
            shutil.copytree(EXAMPLE, root)
            fixture = ROOT / "tests/fixtures" / ("v" + version)
            shutil.copytree(fixture, root, dirs_exist_ok=True)
            old = read(root / "AGENTS.md")
            self.assertIn("version " + version, " ".join(CHECK["run"](root)[1]))
            saved = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()
                     and p.name not in ("AGENTS.md", "check.py", "STATUS.md")}
            note = root / "00_admin/sessions/2026-12-28_1000_upgrade.md"
            note.write_text("Status: open\nUpgrade the records", encoding="utf-8")
            status = root / "00_admin/STATUS.md"
            status.write_text(re.sub(r"Latest session note: .*", "Latest session note: sessions/" + note.name,
                                     read(status)), encoding="utf-8")
            shutil.copyfile(SKILL / "scripts/check.py", root / "00_admin/check.py")
            self.assertIn("version " + version, " ".join(CHECK["run"](root)[1]))
            heading = "## Accented letters on Windows"
            updated = old.split(heading)[0] + heading + read(SKILL / "assets/AGENTS.md").split(heading)[1]
            (root / "AGENTS.md").write_text(updated, encoding="utf-8")
            note.write_text("Status: closed\nUpgraded from " + version + " to " + VERSION, encoding="utf-8")
            self.assertEqual(updated, read(EXAMPLE / "AGENTS.md"))
            self.assertEqual(CHECK["run"](root)[1], [])
            self.assertEqual(saved, {p: p.read_bytes() for p in saved})
            self.assertIn("never names a single branch", read(root / "00_admin/DECISIONS.md"))

    def test_large_history_and_spanish(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "survey"
            shutil.copytree(EXAMPLE, root)
            sessions = root / "00_admin/sessions"
            for i in range(500):
                p = sessions / ("2025-01-01_%02d%02d_nota.md" % divmod(i, 60))
                state = "open" if i == 0 else "closed"
                p.write_text("Status: " + state + "\nDecisión tomada. El informe está listo.", encoding="utf-8")
            notes, problems = CHECK["run"](root)
            self.assertEqual(len(notes), 503)
            self.assertIn("0000_nota.md is open", " ".join(problems))
            self.assertNotIn("Damaged", " ".join(problems))

    def test_interrupted_setup(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sessions = root / "00_admin/sessions"
            sessions.mkdir(parents=True)
            (sessions / "2026-01-01_0000_setup.md").write_text("Status: open", encoding="utf-8")
            issues = " ".join(CHECK["run"](root)[1])
            self.assertIn("setup.md is open", issues)
            self.assertIn("Missing:", issues)

    @unittest.skipUnless(sys.version_info >= (3, 10), "trial runner requires Python 3.10")
    def test_trial_fixtures(self):
        try:
            import docx  # noqa: F401
        except ImportError:
            self.skipTest("optional python-docx unavailable")
        trial = runpy.run_path(str(ROOT / "tests/trials/run.py"))
        for app in trial["PROGRAMS"]:
            line = " ".join(map(str, trial["command"](app, "Hello", "some-model", "low", "some-session")))
            for part in ("Hello", "some-model", "low", "some-session"):
                self.assertIn(part, line, app)
        for case in trial["REQUESTS"]:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                trial["build"](case, root)
                issues = " ".join(CHECK["run"](root)[1])
                if case in ("cold", "quiet"):
                    self.assertEqual(issues, "")
                if case in ("cut", "story"):
                    self.assertIn("is open", issues)
                if case in ("story", "word"):
                    self.assertIn("changed after", issues)
                if case in ("upgrade", "update"):
                    self.assertIn("bring the project up to date", issues)
                if case == "check":
                    self.assertIn("CLAUDE.md holds more", issues)
                if case in ("setup", *trial["RUNNING"]):
                    self.assertIn("Missing:", issues)
                if case == "ownrules":
                    rules = (root / "AGENTS.md").read_bytes()
                    for rule in trial["LATE_RULES"]:  # Codex must not see them without the settings line
                        self.assertGreater(rules.find(rule.encode("utf-8")), CHECK["CODEX_BYTES"])
