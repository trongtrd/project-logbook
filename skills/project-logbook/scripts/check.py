"""Check the records of a project set up with project-logbook. It reads and never writes.

Usage: python check.py [project folder]
Without a folder it checks the project that contains this file's 00_admin folder,
or else the current folder. It needs Python 3.8 or later and nothing else.

It compares file times. It cannot see a deleted file, a copy that kept its older date,
or an edit that Git has checked out again, because Git gives every file a new time.
"""
import os
import re
import stat
import sys
import time
import zipfile
from pathlib import Path

VERSION = "1.1"  # the same number stands in assets/AGENTS.md and at the top of CHANGELOG.md
LIMITS = {"AGENTS.md": 10000, "00_admin/STATUS.md": 4000, "00_admin/DECISIONS.md": 12000}  # characters
NOTE_LIMIT = 3000
SCAN_SECONDS = 10  # stop here on very large folders, and say so
GRACE_SECONDS = 60  # sync programs and copies shift file times a little
SHOW = 10
SKIP_FOLDERS = {"00_admin", "node_modules", "__pycache__"}  # and every Python environment
SKIP_FILES = {"desktop.ini", "thumbs.db", "claude.md"}
# Dropbox, Nextcloud, Syncthing, and OneDrive on a computer that kept the name Windows gave it
CONFLICT = re.compile(
    r"conflicted copy|\([^)]*case conflict|sync-conflict-|copie en conflit|copia en conflicto|in konflikt stehende"
    r"|-(desktop|laptop)-[0-9a-z]{7,8}(-\d+)?\.\w+$",
    re.I,
)
# Letters after a wrong conversion. What UTF-8 looks like when it is read as Windows text: "dá»¯ liá»‡u".
# Closing quotes, dashes and hard spaces are left out, because they also follow a letter in correct text.
AFTER = "\u0080-\u009f\u00a1-\u00ba\u00bc-\u00bf\u0152\u0153\u0160\u0161\u0178\u017d\u017e\u0192\u02c6\u02dc\u2020-\u2022\u2030\u2039\u20ac\u2122"
DAMAGED = re.compile(
    "[\u00c2-\u00c6\u00ce-\u00d1][%s]|[\u00e0-\u00ef][%s\u00bb][%s\u00bb\u2018-\u201e\u203a]|\ufffd|\\x00" % (AFTER, AFTER, AFTER)
)
# Letters that were replaced by a question mark: "d? li?u", or "?????? ????" in other scripts
LOST = re.compile(r"[a-z\u00df-\u024f\u1e00-\u1eff]\?+[a-z\u00df-\u024f\u1e00-\u1eff]|\?{3,}[^\w?]+\?{2,}")
NOT_TEXT = re.compile(r"[/\\=]|\.\w")  # links, paths and settings hold question marks of their own
TEXT_FILES = (".docx", ".md", ".txt")
NOT_ON_DISK = 0x401000  # Windows marks on files that a sync program would have to download first
NOTE_NAME = re.compile(r"\d{4}-\d{2}-\d{2}_\d{4}_[^/\\()\[\]]+\.md")


def read(path):
    try:
        return path.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        return ""


def document_text(path):
    """The first part of a .docx, .md or .txt file, or nothing if it cannot be read or is not on this computer."""
    try:
        if getattr(path.stat(), "st_file_attributes", 0) & NOT_ON_DISK:
            return ""
        if path.suffix.lower() == ".docx":
            with zipfile.ZipFile(path) as package, package.open("word/document.xml") as part:
                xml = part.read(5_000_000).decode("utf-8", errors="replace")
            return re.sub(r"<[^>]+>", "", xml.replace("</w:p>", "\n"))
        with path.open("rb") as file:
            start = file.read(1_000_000)
        utf16 = path.suffix.lower() == ".txt" and start.startswith((b"\xff\xfe", b"\xfe\xff"))
        return start.decode("utf-16" if utf16 else "utf-8-sig", errors="replace")
    except Exception:  # a damaged document must not stop the whole check
        return ""


def is_damaged(text):
    text = re.sub(r"```.*?```|`[^`\n]*`", " ", text, flags=re.S)
    plain = " ".join(word for word in text.split() if not NOT_TEXT.search(word))
    return len(DAMAGED.findall(text)) >= 3 or len(LOST.findall(plain)) >= 3


def label(text, name):
    """Value of a 'Name: value' line. Bold and list marks around the name are allowed."""
    found = re.search(r"^[\s>*-]*%s\**:\**[ \t]*(.*)$" % re.escape(name), text, re.M | re.I)
    return found.group(1).strip().strip("*`").strip() if found else ""


def day(seconds):
    try:
        return time.strftime("%Y-%m-%d %H:%M", time.localtime(seconds))
    except (OSError, OverflowError, ValueError):
        return "impossible date"


def is_link(entry):
    if entry.is_symlink():
        return True
    tag = getattr(entry.stat(follow_symlinks=False), "st_reparse_tag", 0)
    return tag != 0 and tag == getattr(stat, "IO_REPARSE_TAG_MOUNT_POINT", None)  # a Windows junction


def scan(root, skips):
    """Files under root as (relative path, modified time), and the folders that were not read."""
    files, unread, stop = [], [], time.monotonic() + SCAN_SECONDS
    folders = [root]
    while folders:
        folder = folders.pop(0)
        if time.monotonic() > stop:
            unread.append(folder.relative_to(root).as_posix())
            continue
        try:
            entries = list(os.scandir(folder))
        except OSError:
            unread.append(folder.relative_to(root).as_posix())
            continue
        if any(entry.name == "pyvenv.cfg" for entry in entries):
            continue
        for entry in entries:
            path = Path(entry.path)
            relative = path.relative_to(root).as_posix()
            try:
                if entry.is_dir():
                    if entry.name.startswith(".") or entry.name.lower() in SKIP_FOLDERS or relative.lower() in skips:
                        continue
                    (unread if is_link(entry) else folders).append(relative if is_link(entry) else path)
                elif entry.is_file() and not (entry.name.startswith((".", "~$")) or entry.name.lower() in SKIP_FILES):
                    files.append((relative, entry.stat().st_mtime))
            except OSError:
                unread.append(relative)
    return files, unread


def check_records(root, notes, problems):
    """Records that are empty, still hold the template's {placeholders}, or are too long."""
    records = [(name, root / name, limit) for name, limit in LIMITS.items()]
    records += [("00_admin/sessions/" + note.name, note, NOTE_LIMIT) for note in notes[-3:]]
    for name, path, limit in records:
        if not path.is_file():
            continue
        text = read(path)
        left = re.findall(r"\{[^{}\n]+\}", re.sub(r"`[^`\n]*`", "", text))
        if not text.strip():
            problems.append("%s is empty or cannot be opened. Find out why before you rely on the other records." % name)
        elif left:
            problems.append("%s still holds text from the template: %s. Fill it in or remove it." % (name, ", ".join(left[:3])))
        if len(text) > limit:
            problems.append("%s has %d characters and the limit is %d. Shorten it." % (name, len(text), limit))


def check_text(root, notes, files, problems):
    newest = sorted((f for f in files if f[0].lower().endswith(TEXT_FILES)), key=lambda f: -f[1])[:SHOW]
    paths = [*(root / name for name in LIMITS), *notes[-3:], *(root / name for name, _ in newest)]
    damaged = [path.relative_to(root).as_posix() for path in dict.fromkeys(paths) if is_damaged(document_text(path))]
    if damaged:
        problems.append("Damaged accented letters in: %s. The text seems to have been saved with the wrong encoding. Look at it, and write it again if it is damaged." % "; ".join(damaged))


def check_version(root, problems):
    if not (root / "00_admin/check.py").is_file():
        return  # not set up with project-logbook
    found = re.match(r"\d+(\.\d+)+", label(read(root / "AGENTS.md"), "Logbook version"))
    if not found:
        problems.append("AGENTS.md has no line 'Logbook version: <number>', so nobody can tell which rules this project follows.")
    elif found.group() != VERSION:
        older = [int(n) for n in found.group().split(".")] < [int(n) for n in VERSION.split(".")]
        advice = "Run the check command of the project-logbook skill to bring the project up to date." if older else "This copy of the script is older. Replace it with the one from the newest project-logbook skill."
        problems.append("AGENTS.md follows logbook version %s and this script is version %s. %s" % (found.group(), VERSION, advice))


def check_claude_file(root, problems):
    own = root / "CLAUDE.md"
    if own.is_file():
        if read(own).strip() != "@AGENTS.md":
            problems.append("CLAUDE.md holds more than the line @AGENTS.md. Move its rules to AGENTS.md, so that every app follows the same ones.")
        return
    for parent in root.parents:
        if (parent / "CLAUDE.md").is_file():
            problems.append("%s hides this project's AGENTS.md from Claude. Add a CLAUDE.md here with the single line @AGENTS.md." % (parent / "CLAUDE.md"))
            return


def check_status(root, notes, problems):
    status = read(root / "00_admin/STATUS.md")
    if not status.strip():
        return  # check_records reports it
    named = label(status, "Latest session note")
    found = NOTE_NAME.search(named)
    newest = notes[-1].name if notes else ""
    if (found.group() if found else "") != newest:
        problems.append("STATUS.md names '%s' as the latest session note, but the newest one is %s. Read both and correct STATUS.md." % (named or "nothing", newest or "missing"))
    for text in dict.fromkeys(re.findall(r"`([^`\n]+)`", status)):
        first = text.replace("\\", "/").split("/")[0]
        looks_like_path = "/" in text and not re.search(r"[{}*<>|]", text) and (
            re.match(r"\d\d_", first) or (first and ((root / first).is_dir() or (root / "00_admin" / first).is_dir())))
        if looks_like_path and not ((root / text).exists() or (root / "00_admin" / text).exists()):
            problems.append("STATUS.md points to `%s`, which does not exist. Correct the path, unless the file is still to be made." % text)


def check_notes(root, problems):
    folder = root / "00_admin/sessions"
    found = sorted(p for p in folder.glob("*.md") if not p.name.startswith("_")) if folder.is_dir() else []
    notes = [p for p in found if NOTE_NAME.fullmatch(p.name) and not CONFLICT.search(p.name)]
    for path in found:
        if path not in notes and not CONFLICT.search(path.name):
            problems.append("Session note '%s' is not named YYYY-MM-DD_HHMM_topic.md, so it cannot be put in order." % path.name)
    for path in notes:
        state = label(read(path), "Status").lower()
        if not state.startswith("closed"):
            problems.append("Session note %s is %s. That session was cut off or is still running. Ask the user which before you change its files." % (path.name, "open" if state.startswith("open") else "without a clear Status line"))
    return notes


def check_files(root, notes, problems):
    skips = label(read(root / "AGENTS.md"), "Check skips")
    skips = {re.sub(r"^(\./)+", "", s.strip(" `").replace("\\", "/")).strip("/").lower() for s in skips.split(",")} - {"", "none"}
    files, unread = scan(root, skips)
    admin = root / "00_admin"
    records = [p.relative_to(root).as_posix() for p in admin.rglob("*") if p.is_file()] if admin.is_dir() else []

    copies = [name for name in [f[0] for f in files] + records if CONFLICT.search(Path(name).name)]
    own = re.compile(r"(AGENTS|00_admin/STATUS|00_admin/DECISIONS)[ (_-].*\.md", re.I)
    copies += [n for n in [f[0] for f in files] + records if own.fullmatch(n) and n not in copies]
    if copies:
        more = "" if len(copies) <= SHOW else " and %d more" % (len(copies) - SHOW)
        problems.append("%d file(s) look like second copies made by a sync program: %s%s. Compare each with its original and let the user choose." % (len(copies), "; ".join(copies[:SHOW]), more))

    if notes:
        last = max(p.stat().st_mtime for p in notes)
        if last > time.time() + 86400:
            problems.append("The latest session note was saved on %s, which is in the future, so files changed after it cannot be found. Check the computer's clock and compare the dates yourself." % day(last))
        changed = sorted((f for f in files if f[1] > last + GRACE_SECONDS), key=lambda f: -f[1])
        if changed:
            shown = ["%s (%s)" % (name, day(when)) for name, when in changed[:SHOW]]
            more = "" if len(changed) <= SHOW else " and %d more" % (len(changed) - SHOW)
            problems.append("%d file(s) changed after the latest session note was saved: %s%s. Treat them as the newest versions." % (len(changed), "; ".join(shown), more))
    if unread:
        problems.append("Not scanned, because it is a link, cannot be opened or took longer than %d seconds: %s. Look there yourself, or name the folder after 'Check skips:' in AGENTS.md." % (SCAN_SECONDS, ", ".join(unread[:SHOW])))
    return files


def run(root):
    problems = []
    missing = [n for n in [*LIMITS, "00_admin/sessions"] if not (root / n).exists()]
    if missing:
        problems.append("Missing: %s." % ", ".join(missing))
    notes = check_notes(root, problems)
    check_records(root, notes, problems)
    check_status(root, notes, problems)
    files = check_files(root, notes, problems)
    check_text(root, notes, files, problems)
    check_version(root, problems)
    check_claude_file(root, problems)
    return notes, problems


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    here = Path(__file__).resolve().parent
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent if here.name == "00_admin" else Path.cwd()
    if not root.is_dir():
        sys.exit("There is no folder at %s." % root)
    root = root.resolve()
    notes, problems = run(root)
    print("Checked: %s" % root)
    print("Latest session note: %s" % (notes[-1].name if notes else "none"))
    if not problems:
        print("Nothing to look at.")
        return
    print("%d thing(s) to look at:" % len(problems))
    for number, problem in enumerate(problems, 1):
        print("%d. %s" % (number, problem))


if __name__ == "__main__":
    main()
