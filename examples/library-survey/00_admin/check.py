"""Check the records of a project set up with project-logbook. It reads and never writes.

Usage: python check.py [--all] [--files] [project folder]
Use --all to list every finding instead of the first ten per group.
Changed files come last. More than 30 of them are counted by folder; use --files to list every path.
Without a folder it checks the project that contains this file's 00_admin folder,
or else the current folder. It needs Python 3.8 or later and nothing else.

In a project that was half finished when the logbook arrived, 00_admin/SESSIONS.md holds the session rules and the
labels, and AGENTS.md holds the user's own rules below a marker line. The check never asks to shorten those.

It compares file times. It cannot see a deleted file, a copy that kept its older date,
or an edit that Git has checked out again, because Git gives every file a new time.
"""
import argparse
from collections import deque
import os
import re
import stat
import sys
import time
import zipfile
from pathlib import Path

VERSION = "1.4"  # the same number stands in assets/AGENTS.md and at the top of CHANGELOG.md
LIMITS = {"AGENTS.md": 10000, "00_admin/STATUS.md": 4000, "00_admin/DECISIONS.md": 12000}  # characters
NOTE_LIMIT = 3000
SESSIONS = "00_admin/SESSIONS.md"
MARKER = "<!-- End of the logbook part."  # in AGENTS.md of a half-finished project; the user's own text follows it
OWN_RECORDS = {"00_admin/" + name for name in ("status.md", "decisions.md", "sessions.md", "check.py", "sessions", "archive")}
CODEX_BYTES = 32768  # Codex loads no more of the rule files, unless .codex/config.toml says so
SCAN_SECONDS = 10  # stop here on very large folders, and say so
GRACE_SECONDS = 60  # sync programs and copies shift file times a little
SHOW = 10
SHOW_CHANGED, SHOW_FOLDERS = 30, 20  # Git or a sync program can give every file a new time at once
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
    """The first part of a .docx, .md or .txt file, or None if it cannot be read or is not on this computer."""
    try:
        if getattr(path.stat(), "st_file_attributes", 0) & NOT_ON_DISK:
            return None
        if path.suffix.lower() == ".docx":
            with zipfile.ZipFile(path) as package, package.open("word/document.xml") as part:
                xml = part.read(5_000_000).decode("utf-8", errors="replace")
            return re.sub(r"<[^>]+>", "", xml.replace("</w:p>", "\n"))
        with path.open("rb") as file:
            start = file.read(1_000_000)
        utf16 = path.suffix.lower() == ".txt" and start.startswith((b"\xff\xfe", b"\xfe\xff"))
        return start.decode("utf-16" if utf16 else "utf-8-sig", errors="replace")
    except Exception:  # a damaged document must not stop the whole check
        return None


def is_damaged(text):
    text = re.sub(r"```.*?```|`[^`\n]*`", " ", text, flags=re.S)
    plain = " ".join(word for word in text.split() if not NOT_TEXT.search(word))
    return len(DAMAGED.findall(text)) >= 3 or len(LOST.findall(plain)) >= 3


def values(text, name):
    """Labels must occupy their own lines. Allow Markdown lists and bold."""
    pattern = r"^[ \t>*-]*%s\**:\**[ \t]*(.*)$" % re.escape(name)
    return [v.strip().strip("*`").strip()
            for v in re.findall(pattern, text, re.M | re.I)]


def label(text, name):
    matches = values(text, name)
    return matches[0] if len(matches) == 1 else ""


def is_running(root):
    """Was the logbook added to a project that was already under way?"""
    return MARKER in read(root / "AGENTS.md") or bool(values(read(root / SESSIONS), "Logbook version"))


def rules_file(root):
    """The file that holds the labels for this script."""
    return SESSIONS if is_running(root) else "AGENTS.md"


def day(seconds):
    try:
        return time.strftime("%Y-%m-%d %H:%M", time.localtime(seconds))
    except (OSError, OverflowError, ValueError):
        return "impossible date"


def linked(path):
    """Do not follow file links, directory links or Windows junctions."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        return False
    except OSError:
        return True
    return (stat.S_ISLNK(info.st_mode) or
            getattr(info, "st_reparse_tag", 0) == getattr(stat, "IO_REPARSE_TAG_MOUNT_POINT", -1))


def scan(root, skips, deadline, admin=()):
    """With admin, list everything in these record folders. Without it, list the project's other files."""
    files, unread = [], []
    folders = deque(admin or [root])
    while folders:
        folder = folders.popleft()
        relative = folder.relative_to(root).as_posix()
        if time.monotonic() > deadline:
            unread.append(relative + " (time limit reached, scan incomplete)")
            break
        if linked(folder):
            unread.append(relative)
            continue
        try:
            if not admin and folder != root and (folder / "pyvenv.cfg").is_file():
                continue
            with os.scandir(folder) as entries:
                for entry in entries:
                    if time.monotonic() > deadline:
                        unread.append(relative + " (time limit reached, scan incomplete)")
                        return files, unread
                    path = Path(entry.path)
                    name = path.relative_to(root).as_posix()
                    if not admin and (entry.name.startswith((".", "~$")) or name.lower() in skips):
                        continue
                    try:
                        if linked(path):
                            unread.append(name)
                        elif entry.is_dir(follow_symlinks=False):
                            if admin or name == "00_admin" or entry.name.lower() not in SKIP_FOLDERS:
                                folders.append(path)
                        elif entry.is_file(follow_symlinks=False):
                            if admin or entry.name.lower() not in SKIP_FILES:
                                files.append((name, entry.stat(follow_symlinks=False).st_mtime))
                    except OSError:
                        unread.append(name)
        except OSError:
            unread.append(relative)
    return files, unread


def check_records(root, notes, problems, deadline):
    """Records that are empty, still hold the template's {placeholders}, or are too long."""
    records = [(name, root / name, limit) for name, limit in LIMITS.items()]
    if is_running(root):  # the user's own rules have no limit
        records = [("AGENTS.md", root / "AGENTS.md", None), (SESSIONS, root / SESSIONS, LIMITS["AGENTS.md"]), *records[1:]]
    records += [("00_admin/sessions/" + note.name, note, NOTE_LIMIT) for note in notes]
    for name, path, limit in records:
        if time.monotonic() > deadline:
            problems.append("Not scanned: remaining records (time limit reached).")
            break
        if not path.is_file():
            continue
        text = read(path).split(MARKER)[0]  # braces in the user's own text are not ours
        left = re.findall(r"\{[^{}\n]+\}", re.sub(r"`[^`\n]*`", "", text))
        if "{path}" in text and "{path}" not in left:
            left.append("{path}")
        if not text.strip():
            problems.append("%s is empty or cannot be opened. Find out why before you rely on the other records." % name)
        elif left:
            problems.append("%s still holds text from the template: %s. Fill it in or remove it." % (name, ", ".join(left[:3])))
        if limit and len(text) > limit:
            problems.append("%s has %d characters and the limit is %d. Shorten it." % (name, len(text), limit))


def check_text(root, notes, files, problems, deadline):
    newest = sorted((f for f in files if f[0].lower().endswith(TEXT_FILES)), key=lambda f: -f[1])[:SHOW]
    paths = [*(root / name for name in (*LIMITS, SESSIONS)), *notes[-3:], *(root / name for name, _ in newest)]
    damaged = []
    for path in dict.fromkeys(paths):
        if time.monotonic() > deadline:
            problems.append("Not scanned: remaining text samples (time limit reached).")
            break
        if not path.exists():
            continue
        if linked(path):
            problems.append("Not scanned: linked file %s." % path.relative_to(root))
            continue
        sample = document_text(path)
        if sample is None:
            problems.append("Could not read text from %s. Check it manually." % path.relative_to(root).as_posix())
        elif is_damaged(sample):
            damaged.append(path.relative_to(root).as_posix())
    if damaged:
        problems.append("Damaged accented letters in: %s. The text seems to have been saved with the wrong encoding. Look at it, and write it again if it is damaged." % "; ".join(damaged))


def check_version(root, problems):
    source = rules_file(root)
    if not (root / "00_admin/check.py").is_file() and not values(read(root / source), "Logbook version"):
        return  # not set up with project-logbook
    found = re.fullmatch(r"[0-9]{1,6}(\.[0-9]{1,6}){1,3}", label(read(root / source), "Logbook version"))
    script = root / "00_admin/check.py"
    if found and script.is_file():
        version = re.search(r'^VERSION = "([^"]+)"', read(script), re.M)
        if not version or version.group(1) != found.group():
            problems.append("The project checker version is missing or differs from %s. Review the upgrade before relying on it." % source)
    if not found:
        problems.append("%s has no line 'Logbook version: <number>', so nobody can tell which rules this project follows." % source)
    elif found.group() != VERSION:
        older = [int(n) for n in found.group().split(".")] < [int(n) for n in VERSION.split(".")]
        advice = "Run the check command of the project-logbook skill to bring the project up to date." if older else "This copy of the script is older. Replace it with the one from the newest project-logbook skill."
        problems.append("%s follows logbook version %s and this script is version %s. %s" % (source, found.group(), VERSION, advice))


def check_claude_file(root, problems):
    own = root / "CLAUDE.md"
    if own.is_file() and is_running(root):
        text, agents = read(own), read(root / "AGENTS.md")
        if MARKER not in agents:
            problems.append("AGENTS.md has lost the line that starts with '%s'. Put it back between the logbook part and the user's own text." % MARKER)
        elif MARKER in text:
            if text.split(MARKER)[0].strip() != agents.split(MARKER)[0].strip():
                problems.append("The logbook parts at the top of AGENTS.md and CLAUDE.md differ. Find out which one is right and make them the same.")
        elif not re.search(r"^@(\./)?AGENTS\.md\s*$", text, re.M):
            problems.append("CLAUDE.md does not lead Claude to the logbook. Give it the line @AGENTS.md or the logbook part of AGENTS.md.")
        return
    if own.is_file():
        if read(own).strip() != "@AGENTS.md":
            problems.append("CLAUDE.md holds more than the line @AGENTS.md. Move its rules to AGENTS.md, so that every app follows the same ones.")
        return
    for parent in root.parents:
        if (parent / "CLAUDE.md").is_file():
            problems.append("%s hides this project's AGENTS.md from Claude. Add a CLAUDE.md here with the single line @AGENTS.md." % (parent / "CLAUDE.md"))
            return


def check_codex_limit(root, problems):
    size = len(read(root / "AGENTS.md").encode("utf-8"))
    settings = re.split(r"^[ \t]*\[", read(root / ".codex/config.toml"), flags=re.M)[0]
    found = re.search(r"^[ \t]*project_doc_max_bytes[ \t]*=[ \t]*([0-9_]+)", settings, re.M)
    if size > max(CODEX_BYTES, int(found.group(1).replace("_", "") or 0) if found else 0):
        problems.append("AGENTS.md has %d bytes and Codex does not load all of it. Put this line at the top of .codex/config.toml: project_doc_max_bytes = 262144" % size)


def planned_folders(root):
    """The folders in the table of AGENTS.md. Each one is created when its first file arrives."""
    rows = re.findall(r"^\|\s*`([^`.\n]+)`\s*\|", read(root / "AGENTS.md"), re.M)
    return {row.replace("\\", "/").strip("/") for row in rows}


def check_reference(root, text, problems):
    for base in (root, root / "00_admin"):
        candidate = base
        for part in Path(text).parts:
            candidate = candidate / part
            if linked(candidate):
                problems.append("Not scanned: linked STATUS.md reference %s." % text)
                return
        if candidate.exists():
            return
    if text.strip("/") in planned_folders(root):
        return
    problems.append("STATUS.md points to `%s`, which does not exist. Correct the path, unless the file is still to be made." % text)


def check_status(root, notes, problems):
    status = read(root / "00_admin/STATUS.md")
    if not status.strip():
        return  # check_records reports it
    named = label(status, "Latest session note")
    target = re.fullmatch(r"\[[^]]*\]\(([^)]+)\)", named)
    ref = (target.group(1) if target else named).replace("\\", "/")
    newest = notes[-1].name if notes else ""
    if not newest or ref not in ("sessions/" + newest, "00_admin/sessions/" + newest):
        problems.append("STATUS.md names '%s' as the latest session note, but the newest one is %s. Read both and correct STATUS.md." % (named or "nothing", newest or "missing"))
    for text in dict.fromkeys(re.findall(r"`([^`\n]+)`", status)):
        text = text.replace("\\", "/")
        if ".." in text.split("/") or text.startswith("/") or re.match(r"^[A-Za-z]:", text):
            problems.append("Check the out-of-project reference in STATUS.md: %s." % text)
            continue
        first = text.split("/")[0]
        looks_like_path = "/" in text and not re.search(r"[{}*<>|]", text) and (
            re.match(r"\d\d_", first) or (first and ((root / first).is_dir() or (root / "00_admin" / first).is_dir())))
        if looks_like_path:
            check_reference(root, text, problems)


def check_notes(root, problems, records, deadline):
    folder = root / "00_admin/sessions"
    found = sorted(root / name for name in records if (root / name).parent == folder
                   and name.endswith(".md") and (root / name).name != "_template.md")
    notes = [p for p in found if NOTE_NAME.fullmatch(p.name) and not CONFLICT.search(p.name)]
    valid = set(notes)
    for path in found:
        if path not in valid and not CONFLICT.search(path.name):
            problems.append("Session note '%s' is not named YYYY-MM-DD_HHMM_topic.md, so it cannot be put in order." % path.name)
    for path in notes:
        if time.monotonic() > deadline:
            problems.append("Not scanned: remaining session states (time limit reached).")
            break
        state = label(read(path), "Status").lower()
        if state != "closed":
            problems.append("Session note %s is %s. That session was cut off or is still running. Ask the user which before you change its files." % (path.name, "open" if state == "open" else "without a clear Status line"))
    return notes


def listed(group, every=False):
    """One line for each changed file, newest first, or one for each folder if there are many."""
    if every or len(group) <= SHOW_CHANGED:
        return "".join("\n   - %s (%s)" % (name, day(stamp)) for name, stamp in group)
    folders = {}
    for name, stamp in group:
        folder = "/".join(name.split("/")[:-1][:2])
        folders.setdefault(folder, []).append((name[len(folder):].lstrip("/"), stamp))
    rows = sorted(folders.items(), key=lambda row: -len(row[1]))
    lines = ["%s: %d file(s), the newest is %s (%s)" % (folder or "top folder", len(files), files[0][0], day(files[0][1])) for folder, files in rows[:SHOW_FOLDERS]]
    if len(rows) > SHOW_FOLDERS:
        lines.append("%d more folders: %d file(s)" % (len(rows) - SHOW_FOLDERS, sum(len(files) for _, files in rows[SHOW_FOLDERS:])))
    return "".join("\n   - " + line for line in lines) + "\n   Use --files to list every path."


def check_files(root, notes, problems, records=(), deadline=None, show=SHOW, every=False):
    """Return the files of the project and the findings about changed ones, which belong at the end."""
    if deadline is None:
        deadline = time.monotonic() + SCAN_SECONDS
    source = rules_file(root)
    skips = label(read(root / source), "Check skips")
    skips = {re.sub(r"^(\./)+", "", s.strip(" `").replace("\\", "/")).strip("/").lower() for s in skips.split(",")} - {"", "none"}
    # in a half-finished project, the user's own files in 00_admin are project files like any other
    skips |= OWN_RECORDS if is_running(root) else {"00_admin"}
    files, unread = scan(root, skips, deadline)
    names = [name for name, _ in files] + list(records)
    own = re.compile(r"(AGENTS|00_admin/STATUS|00_admin/DECISIONS|00_admin/SESSIONS)[ (_-].*\.md", re.I)
    copies = [n for n in names if CONFLICT.search(Path(n).name) or own.fullmatch(n)]
    if copies:
        more = "" if len(copies) <= show else " and %d more (use --all)" % (len(copies) - show)
        problems.append("%d file(s) look like second copies made by a sync program: %s%s. Compare each with its original and let the user choose." % (len(copies), "; ".join(copies[:show]), more))

    changed = []
    if notes:
        try:
            last = notes[-1].stat().st_mtime
        except OSError:
            problems.append("Cannot read %s. Check outside edits manually." % notes[-1].name)
        else:
            if last > time.time() + GRACE_SECONDS:
                problems.append("The latest session note was saved on %s, which is in the future. Check the clock and compare dates manually." % day(last))
            changes = sorted((f for f in files if f[1] > last), key=lambda f: -f[1])
            for possible in (False, True):
                group = [(name, stamp) for name, stamp in changes if (stamp <= last + GRACE_SECONDS) == possible]
                if group:
                    title = "Possible outside edits (within 60 seconds)" if possible else "file(s) changed after the latest session note was saved"
                    changed.append("%d %s. Compare contents before using these files.%s" % (len(group), title, listed(group, every)))
    if unread:
        problems.append("Not scanned, because it is a link, cannot be opened or took longer than %d seconds: %s. Look there yourself, or name the folder after 'Check skips:' in %s." % (SCAN_SECONDS, ", ".join(unread[:show]), source))
    return files, changed


def run(root, show=SHOW, every=False):
    problems = []
    deadline = time.monotonic() + SCAN_SECONDS
    admin = root / "00_admin"
    template = "00_admin/sessions/_template.md"
    running, source = is_running(root), rules_file(root)
    core = [*LIMITS, *([SESSIONS] if running else []), "00_admin/sessions"]
    required = [*core, template, "00_admin/check.py", "CLAUDE.md"]
    for name in ["00_admin", *required]:
        if linked(root / name):
            return [], ["Not scanned: linked or inaccessible record %s. Check it manually." % name]
    configured = running or bool(label(read(root / source), "Logbook version")) or (admin / "check.py").is_file()
    files = required if configured else core
    missing = [n for n in files if not ((root / n).is_dir() if n == "00_admin/sessions" else (root / n).is_file())]
    if missing:
        problems.append("Missing: %s." % ", ".join(missing))
    if len(values(read(root / source), "Check skips")) > 1:
        return [], ["Duplicate Check skips labels. Resolve the intended exclusions before scanning."]
    if configured and not label(read(root / source), "Check skips"):
        problems.append("%s needs a Check skips line. Specify exclusions or none." % source)
    if configured and template not in missing and label(read(root / template), "Status") != "open":
        problems.append("%s needs a single Status: open line." % template)
    records = []
    if admin.is_dir():
        places = [folder for folder in (admin / "sessions", admin / "archive") if folder.is_dir()] if running else [admin]
        entries, unread = scan(root, set(), deadline, places) if places else ([], [])
        records = [name for name, _ in entries]
        if unread:
            problems.append("Not scanned in 00_admin: %s" % ", ".join(unread[:show]))
    notes = check_notes(root, problems, records, deadline)
    if len(notes) > 1 and notes[-1].name[:15] == notes[-2].name[:15]:
        problems.append("Two latest notes share a minute. Confirm their order and check outside edits manually.")
    if configured and not notes:
        problems.append("No session notes found. Check the setup or recover missing notes.")
    check_records(root, notes, problems, deadline)
    check_status(root, notes, problems)
    files, changed = check_files(root, notes, problems, records, deadline, show, every)
    check_text(root, notes, files, problems, deadline)
    check_version(root, problems)
    check_claude_file(root, problems)
    check_codex_limit(root, problems)
    return notes, problems + changed


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all", action="store_true", help="list every finding, also when a group has more than ten")
    parser.add_argument("--files", action="store_true", help="list the path of every changed file")
    parser.add_argument("folder", nargs="?", type=Path)
    args = parser.parse_args()
    root = args.folder or (here.parent if here.name == "00_admin" else Path.cwd())
    if not root.is_dir():
        sys.exit("There is no folder at %s." % root)
    root = root.resolve()
    notes, problems = run(root, sys.maxsize if args.all else SHOW, args.files)
    print("Checked: %s" % root)
    print("Latest session note: %s" % (notes[-1].name if notes else "none"))
    print("Scope: records and file times; text samples from up to 10 recent documents and 3 notes. Skips apply.")
    if not problems:
        print("Nothing to look at.")
        return
    print("%d thing(s) to look at:" % len(problems))
    for number, problem in enumerate(problems, 1):
        print("%d. %s" % (number, problem))


if __name__ == "__main__":
    main()
