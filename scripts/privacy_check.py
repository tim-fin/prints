#!/usr/bin/env python3
"""Looks for keys, names, addresses and other identifiable details.

    scripts/privacy_check.py --all            every file at HEAD
    scripts/privacy_check.py --staged         the files in the next commit
    scripts/privacy_check.py --range A..B     every commit, message and author in a range
    scripts/privacy_check.py --tags           every tag in this clone
    scripts/privacy_check.py --text FILE      one text, such as a commit message (- is stdin)
    scripts/privacy_check.py --event FILE     the text and branch in a GitHub event

Exit 0: found nothing. Exit 1: found something. Exit 2: the check could not run.

The output names the rule and the place, and never the text that matched, because the
output can be public. Private words come from PRIVATE_TERMS, or from
~/.config/prints/private-terms.txt, one on each line. Never put that list in this repo.
This check cannot see what a photo shows, and it finds a name only if the list has it.
"""
import argparse
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import unicodedata
import zipfile

TERMS_FILE = pathlib.Path.home() / ".config/prints/private-terms.txt"
TEXT = {".md", ".txt", ".json", ".py", ".sh", ".yml", ".yaml", ".toml", ".csv", ".svg", ".html"}
GEOMETRY = {".step", ".stp", ".stl", ".model", ".config", ".xml"}
NO_SUFFIX = {".rels", ".gitignore", ".gitattributes", "LICENSE", "pre-commit", "commit-msg", "pre-push"}

# The owner allows this profile name, which GitHub puts on the commits that it merges.
PUBLIC_PROFILES = {"tim-fin": "Tim F"}
# These logins are public on GitHub, so they do not count as private words.
PUBLIC_LOGINS = re.compile(r"(?i)(?<![\w-])(?:tim-fin|the-normal-chris)(?![\w-])")

SAFE_EMAIL = r"(?:git@github\.com|noreply@(?:github|anthropic)\.com|[\w.+-]+@users\.noreply\.github\.com|[\w.+-]+@example\.(?:com|org))"
STATES = "A[KLRZ]|C[AOT]|D[CE]|FL|GA|HI|I[ADLN]|K[SY]|LA|M[ADEINOST]|N[CDEHJMVY]|O[HKR]|PA|RI|S[CD]|T[NX]|UT|V[AT]|W[AIVY]"
RULES = {
    "email address": rf"(?i)(?<![\w.+-])(?!{SAFE_EMAIL}(?![\w.-]))[\w.+-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{{2,}}",
    "home folder path": r"(?i)(?<![\w.])(?:/Users/|/home/|[a-z]:\\+Users\\+|-Users-)(?!runner\b)[\w.-]+",
    "computer name": r"(?i)\b[\w-]*(?:MacBook|iMac|Mac-?mini)[\w-]*\.local\b",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY",
    "access key": r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b|\bgh[pousr]_\w{30,}|\bgithub_pat_\w{30,}|\bsk-[\w-]{20,}|\bxox[abprs]-[\w-]{10,}|\bAIza[\w-]{35}",
    "printer secret": r"(?i)(?<![a-z])(?:access[ _-]?code\W{0,6}(?:is )?\W{0,3}\d{4}[ -]?\d{4}(?!\d)|serial(?:[ _-]?(?:number|no))?\W{0,6}(?:is )?\W{0,3}(?=[a-z]*\d)[a-z0-9]{10,})",
    "password or network name": r"(?i)(?<![a-z])(?:password|passwd|passphrase|ssid|api[_-]?key|(?:client|app)[_-]?secret)[\"'`*]*\s*[:=]\s*[\"'`*]*[a-z0-9][^\s\"'`]{2,}",
    "private Claude link": r"(?i)claude\.ai/(?:code|chat|project|share)/|\b(?:session|cmsg|chan)_[A-Za-z0-9]{16,}",
}
# Geometry holds long lists of numbers, so these rules read only prose, code and metadata.
PROSE_RULES = {
    "phone number": r"(?<![\w.+-])(?:\+?1[ .-]?)?(?:\(\d{3}\) ?\d{3}[ .-]|\d{3}([.-])\d{3}\1)\d{4}(?![\w.-])|(?<![\w.])\+\d{1,3}(?:[ .-]?\d{2,4}){3,4}(?![\w.])",
    "street address": r"(?<![\w./])\d{1,6} (?:[NSEW]{1,2}\.? )?(?:(?:\d+(?:st|nd|rd|th)|[A-Z][a-z]+) ){1,3}(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Drive|Dr|Lane|Ln|Court|Ct|Place|Pl|Way|Terrace|Circle|Parkway|Pkwy|Highway|Hwy)\b"
                      r"|(?<![\w./])\d{1,6} (?:[\w.]+ ){1,3}(?:street|avenue|boulevard|blvd|st|ave|rd)\b",
    "state and ZIP code": rf"\b(?:{STATES}),? \d{{5}}(?:-\d{{4}})?\b|, [A-Z][a-z]+(?: [A-Z][a-z]+)? \d{{5}}\b",
    "network address": r"(?i)\b(?:192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b|(?:\bip\W{1,3}|//)10(?:\.\d{1,3}){3}\b|\b(?:[0-9a-f]{2}:){5}[0-9a-f]{2}\b",
    "map coordinates": r"(?<![\d.])-?\d{1,2}\.\d{4,}, ?-?\d{1,3}\.\d{4,}(?![\d.])",
}
RULES = {name: re.compile(rule) for name, rule in RULES.items()}
PROSE_RULES = {name: re.compile(rule) for name, rule in PROSE_RULES.items()}
NOREPLY = re.compile(r"(?:\d+\+)?([\w-]+)@users\.noreply\.github\.com")

found = []


def report(place, rule):
    if (place, rule) not in found:
        found.append((place, rule))
        print(f"FOUND {safe(place)}: {rule}")


def load_terms():
    text = os.environ.get("PRIVATE_TERMS", "")
    if not text and TERMS_FILE.is_file():
        text = TERMS_FILE.read_text()
    words = [unicodedata.normalize("NFC", line).split() for line in text.splitlines()]
    letter = r"[^\W\d_]"
    return [re.compile(rf"(?i)(?<!{letter})" + r"[\W_]*".join(map(re.escape, w)) + rf"(?!{letter})")
            for w in words if w and w[0][0] != "#"]


def has_term(text):
    text = PUBLIC_LOGINS.sub("0", unicodedata.normalize("NFC", text))
    return next((m for m in (term.search(text) for term in TERMS) if m), None)


def safe(place):
    """Hides a file name or a branch name that itself matches a rule."""
    hidden = has_term(place) or any(r.search(place) for r in [*RULES.values(), *PROSE_RULES.values()])
    return "(name hidden)" if hidden else place


def scan_text(place, text, prose=True):
    rules = {**RULES, **PROSE_RULES} if prose else RULES
    lines = text.splitlines()
    for number, line in enumerate(lines, 1):
        for name, rule in rules.items():
            if rule.search(line):
                report(f"{place}:{number}", name)
        person = re.match(r"(?i)\s*[a-z-]+-by: (.+?) ?<(.+?)>", line)
        if person:
            scan_person(f"{place}:{number}", *person.groups())
        if has_term(line):
            report(f"{place}:{number}", "word on the private list")
        elif number < len(lines) and not has_term(lines[number]) and has_term(line + "\n" + lines[number]):
            report(f"{place}:{number}", "word on the private list")


def decode(place, data):
    if data.startswith((b"\xff\xfe", b"\xfe\xff")):
        return data.decode("utf-16", "replace")
    if b"\0" in data:
        report(place, "binary data in a text file")
    if data.startswith(b"version https://git-lfs"):
        report(place, "Git LFS file, which this check cannot read")
    text = data.decode("utf-8", "replace")
    if re.search(r"data:(?:image|application)/", text) and pathlib.PurePosixPath(place).suffix != ".py":
        report(place, "embedded file that this check cannot read")
    return text


def scan_geometry(place, suffix, data):
    if suffix == ".stl" and not data[:5] == b"solid":
        if data.startswith(b"version https://git-lfs"):
            decode(place, data)
        # A binary STL has an 80-byte header. The rest is numbers.
        scan_text(f"{place} (header)", data[:80].replace(b"\0", b" ").decode("utf-8", "replace"))
        return
    text = decode(place, data)
    scan_text(place, text, prose=False)
    if suffix in (".step", ".stp"):
        scan_text(f"{place} (header)", text.split("ENDSEC;")[0])
    for name, value in re.findall(r'<metadata[^>]*name="([^"]*)"[^>]*>([^<]*)</metadata>', text):
        scan_text(f"{place} (metadata)", value)
        if "designer" in name.lower() and value.strip():
            report(f"{place} (metadata)", "designer name or account")


def scan_image(place, data):
    """An image must hold no metadata, because metadata can hold a place or an owner."""
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        at = 8
        while at + 8 <= len(data):
            size, kind = int.from_bytes(data[at:at + 4], "big"), data[at + 4:at + 8]
            if kind in (b"eXIf", b"tEXt", b"zTXt", b"iTXt"):
                report(place, "image metadata")
            at += size + 12
            if kind == b"IEND":
                break
        if data[at:]:
            report(place, "extra data after the image")
    elif data.startswith(b"\xff\xd8"):
        at = 2
        while data[at:at + 1] == b"\xff" and data[at + 1:at + 2] != b"\xda" and at + 4 <= len(data):
            # APP0 is the plain JFIF header and APP14 holds the color format.
            if data[at + 1] == 0xFE or (0xE1 <= data[at + 1] <= 0xEF and data[at + 1] != 0xEE):
                report(place, "image metadata")
            at += 2 + int.from_bytes(data[at + 2:at + 4], "big")
        end = data.find(b"\xff\xd9", at)
        if data[at:at + 2] != b"\xff\xda" or end < 0 or data[end + 2:]:
            report(place, "extra or damaged data in the image")
    else:
        report(place, "image type that this check cannot read")


def scan_file(place, data):
    scan_text(f"{place} (file name)", place)
    path = pathlib.PurePosixPath(place.split("!")[-1])
    suffix = path.suffix.lower()
    if suffix == ".3mf":
        if not data.startswith(b"PK"):
            report(place, "3MF that this check cannot open")
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as box:
                scan_text(f"{place} (comment)", box.comment.decode("utf-8", "replace"))
                for item in box.infolist():
                    scan_text(f"{place} (comment)", item.comment.decode("utf-8", "replace"))
                    if item.is_dir():
                        scan_text(f"{place} (folder name)", item.filename)
                    else:
                        scan_file(f"{place}!{item.filename}", box.read(item))
        except (zipfile.BadZipFile, RuntimeError, NotImplementedError):
            report(place, "3MF that this check cannot open")
    elif suffix in (".png", ".jpg", ".jpeg"):
        scan_image(place, data)
    elif suffix in GEOMETRY:
        scan_geometry(place, suffix, data)
    elif suffix in TEXT or path.name in NO_SUFFIX:
        scan_text(place, decode(place, data))
    else:
        report(place, "file type that this check cannot read")


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True).stdout


def scan_person(place, name, email):
    """A commit may show a login or an allowed profile name, with a no-reply address."""
    if (name, email) in (("GitHub", "noreply@github.com"), ("Claude", "noreply@anthropic.com")):
        return
    match = NOREPLY.fullmatch(email)
    if not match:
        report(place, "email that is not a GitHub no-reply address")
    if not match or name not in (match[1], PUBLIC_PROFILES.get(match[1])):
        report(place, "name that is not public on GitHub")


def scan_tag(name):
    """An annotated tag has its own author and message. Returns False if it marks no commit."""
    while (kind := git("cat-file", "-t", name).decode().strip()) == "tag":
        head, _, message = git("cat-file", "tag", name).decode("utf-8", "replace").partition("\n\n")
        scan_text("tag message", message)
        fields = dict(line.split(" ", 1) for line in head.splitlines())
        scan_text("tag name", fields["tag"])
        person = re.match(r"(.*?) ?<(.*)>", fields.get("tagger", ""))
        if person:
            scan_person("tag author", *person.groups())
        name = fields["object"]
    if kind != "commit":
        report("tag", "tag that does not mark a commit")
    return kind == "commit"


def scan_range(commits):
    if not scan_tag(commits.split()[0].split("..")[-1]):
        return
    for commit in git("rev-list", *commits.split()).decode().split():
        short = commit[:7]
        who = git("show", "-s", "--format=%an%x00%ae%x00%cn%x00%ce%x00%B", commit).decode("utf-8", "replace")
        author, author_email, committer, committer_email, message = who.split("\0", 4)
        scan_person(f"commit {short} author", author, author_email)
        scan_person(f"commit {short} committer", committer, committer_email)
        scan_text(f"commit {short} message", message)
        # -m compares a merge commit with each parent, so a change made in the merge counts.
        changed = git("diff-tree", "-r", "-m", "--root", "--no-commit-id", "--name-only", "-z",
                      "--diff-filter=d", commit)
        for path in sorted(set(filter(None, changed.decode("utf-8", "replace").split("\0")))):
            scan_file(path, git("show", f"{commit}:{path}"))


def scan_tree(listing, prefix):
    for path in filter(None, listing.decode("utf-8", "replace").split("\0")):
        scan_file(path, git("show", f"{prefix}:{path}"))


def scan_event(path):
    event = json.loads(pathlib.Path(path).read_text())
    for part in ("pull_request", "issue", "comment"):
        for field in ("title", "body"):
            scan_text(f"{part} {field}", (event.get(part) or {}).get(field) or "")
    head = (event.get("pull_request") or {}).get("head") or {}
    scan_text("branch or tag name", head.get("ref") or event.get("ref") or "")


parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument("--all", action="store_true")
mode.add_argument("--staged", action="store_true")
mode.add_argument("--range")
mode.add_argument("--tags", action="store_true")
mode.add_argument("--text")
mode.add_argument("--event")
args = parser.parse_args()
TERMS = load_terms()
if not TERMS:
    print("warn  no private word list, so this run cannot find names", file=sys.stderr)
try:
    if args.all:
        scan_tree(git("ls-tree", "-r", "--name-only", "-z", "HEAD"), "HEAD")
    elif args.staged:
        scan_tree(git("diff", "--cached", "--name-only", "-z", "--diff-filter=d"), "")
    elif args.range:
        scan_range(args.range)
    elif args.tags:
        for tag in git("for-each-ref", "--format=%(refname)", "refs/tags").decode("utf-8", "replace").split():
            scan_text("tag name", tag)
            scan_tag(tag)
    elif args.event:
        scan_event(args.event)
    else:
        text = sys.stdin.read() if args.text == "-" else pathlib.Path(args.text).read_text()
        # git commit -v shows the change below this line, and Git removes it from the message.
        scan_text("text", text.split("# ------------------------ >8")[0])
except (subprocess.CalledProcessError, OSError, ValueError) as error:
    # The details can hold a file name, so they stay out of the output.
    print(f"the check could not run ({type(error).__name__})", file=sys.stderr)
    sys.exit(2)
print("found something that must not be public" if found else "found nothing private")
sys.exit(1 if found else 0)
