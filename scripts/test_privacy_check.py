#!/usr/bin/env python3
"""Tests privacy_check.py and the hooks with fake data, in a temporary repo that has no
connection to GitHub. The fakes are joined at run time, so this file holds no match.

    scripts/test_privacy_check.py
"""
import io
import json
import os
import pathlib
import struct
import subprocess
import sys
import tempfile
import unittest
import zipfile
import zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHECK = ROOT / "scripts/privacy_check.py"
ENV = {**os.environ, "PRIVATE_TERMS": "Zebulon\nQuxley Vandermoot", "GIT_CONFIG_GLOBAL": os.devnull}
for key in [k for k in ENV if k.startswith("GIT_") and k != "GIT_CONFIG_GLOBAL"]:
    del ENV[key]

BAD_TEXT = {
    "email address": "write to someone" + "@" + "mail-host.net",
    "home folder path": "/Us" + "ers/someone/files",
    "private key": "-----BEGIN RSA " + "PRIVATE KEY-----",
    "access key": "AK" + "IA" + "ABCDEFGHIJKLMNOP",
    "printer secret": "access " + "code: 1234 5678",
    "password or network name": "wifi_pass" + "word=abc",
    "computer name": "Someones-MacBook-" + "Pro.local",
    "private Claude link": "https://claude" + ".ai/code/project/x",
    "phone number": "call (555) " + "555-0100",
    "street address": "42 Fake " + "Street",
    "state and ZIP code": "Nowhere, OR " + "00000",
    "network address": "192." + "168.1.20",
    "map coordinates": "12.34567, " + "-98.76543",
    "word on the private list": "thanks, Zebu" + "lon!",
}
MORE_BAD_TEXT = [
    "BAMBU_ACCESS_" + "CODE=12345678", "SS" + "ID: FakeHouseWifi", "serial 01P00" + "A123456789",
    "zebu" + "lon-hook", "zebu" + "lon_lamp", "Quxley" + "Vandermoot", "Quxley\n" + "Vandermoot",
    "+44 20 " + "7946 0000", "9 NE 45th " + "St", "Town, Texas " + "00000", "42 fake " + "street",
]
GOOD_TEXT = [
    "Use 3 screws in place", "1/4 inch drive socket", "slides 10 mm each way", "SKU HF 10101",
    "100 200 3000", "version 10.2.0.50", "https://example.com/home/page", "tim-fin/prints",
    "the Wi-Fi password and account details", "The first 3 prints",
    "Bambu Studio 02.09.02.65", "256 x 256 x 256 mm", "The .20 hole is 8.4 mm across",
    "1+login@users.noreply.github.com", "git@github.com:owner/repo.git", "a@example.com",
    "Leave out the serial number and the access code.", "Print 3 walls in 20 minutes on this way",
    "actions/checkout@v7.0.1", "https://claude.ai/artifact/abc123", "exported from version 1798506078-4fa1",
]


def png(*chunks):
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    head = chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 0, 0, 0, 0))
    body = chunk(b"IDAT", zlib.compress(b"\0\0"))
    return b"\x89PNG\r\n\x1a\n" + head + b"".join(chunk(*c) for c in chunks) + body + chunk(b"IEND", b"")


def jpeg(*segments):
    parts = b"".join(b"\xff" + bytes([m]) + struct.pack(">H", len(d) + 2) + d for m, d in segments)
    return b"\xff\xd8" + parts + b"\xff\xda\0\2\xff\xd9"


def model(text, name="Title"):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as box:
        box.writestr("3D/3dmodel.model", f'<metadata name="{name}">{text}</metadata>')
    return data.getvalue()


class Text(unittest.TestCase):
    def check(self, text):
        return subprocess.run([sys.executable, CHECK, "--text", "-"], input=text, text=True,
                              capture_output=True, env=ENV)

    def test_each_rule(self):
        for rule, text in BAD_TEXT.items():
            with self.subTest(rule):
                result = self.check(text)
                self.assertEqual(result.returncode, 1)
                self.assertIn(rule, result.stdout)
                self.assertNotIn(text, result.stdout + result.stderr)

    def test_other_forms(self):
        for text in MORE_BAD_TEXT:
            with self.subTest(text):
                self.assertEqual(self.check(text).returncode, 1)

    def test_event(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json") as event:
            json.dump({"pull_request": {"title": "hi", "body": BAD_TEXT["phone number"],
                                        "head": {"ref": "a"}}}, event)
            event.flush()
            result = subprocess.run([sys.executable, CHECK, "--event", event.name], env=ENV,
                                    text=True, capture_output=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("pull_request body", result.stdout)

    def test_normal_text(self):
        for text in GOOD_TEXT:
            with self.subTest(text):
                result = self.check(text)
                self.assertEqual(result.returncode, 0, result.stdout)


class Repo(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.top = pathlib.Path(folder.name)
        self.repo = self.top / "work"
        self.git_at(self.top, "init", "-q", "--bare", "remote.git")
        self.git_at(self.top, "init", "-q", "-b", "main", "work")
        for source in ("scripts/privacy_check.py", ".githooks/pre-commit", ".githooks/commit-msg",
                       ".githooks/pre-push"):
            target = self.repo / source
            target.parent.mkdir(exist_ok=True)
            target.write_bytes((ROOT / source).read_bytes())
            target.chmod(0o755)
        self.git("remote", "add", "origin", str(self.top / "remote.git"))
        self.git("config", "core.hooksPath", ".githooks")
        self.git("config", "user.name", "login")
        self.git("config", "user.email", "1+login@users.noreply.github.com")
        self.git("add", "-A")
        self.assertEqual(self.git("commit", "-qm", "Start").returncode, 0)
        self.assertEqual(self.git("push", "-q", "origin", "main").returncode, 0)

    def git_at(self, folder, *args):
        return subprocess.run(["git", *args], cwd=folder, text=True, capture_output=True, env=ENV)

    def git(self, *args):
        return self.git_at(self.repo, *args)

    def commit(self, name, data, *args):
        (self.repo / name).write_bytes(data)
        self.git("add", "-A")
        return self.git("commit", "-qm", "Change", *args)

    def test_commit_hook(self):
        secret = BAD_TEXT["street address"].encode()
        cases = {
            "note.md": secret,
            "part.3mf": model(BAD_TEXT["word on the private list"]),
            "exif.jpg": jpeg((0xE1, b"Exif\0\0")),
            "text.png": png((b"tEXt", b"Author\0x")),
            "photo.heic": b"x",
            "after.jpg": jpeg((0xE0, b"JFIF\0")) + b"extra",
            "wide.csv": BAD_TEXT["phone number"].encode("utf-16"),
            "address.3mf": model(BAD_TEXT["street address"], "Description"),
            "designer.3mf": model("x", "Designer"),
            "head.step": ("HEADER;" + BAD_TEXT["phone number"] + ";ENDSEC;").encode(),
            "head.stl": BAD_TEXT["email address"].encode().ljust(84, b"\0"),
            "big.stl": b"version https://git-lfs.github.com/spec/v1",
            "Zebu" + "lon.md": b"x",
        }
        for name, data in cases.items():
            with self.subTest(name):
                result = self.commit(name, data)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("Zebu" + "lon", result.stdout + result.stderr)
                self.git("rm", "-qf", "--cached", name)
                (self.repo / name).unlink()

    def test_clean_files_pass(self):
        for name, data in {"note.md": b"hi", "part.3mf": model("cube"), "a.png": png(),
                           "a.stl": b"\0" * 84 + ("Zebu" + "lon ").encode() * 9,
                           "a.jpg": jpeg((0xE0, b"JFIF\0"))}.items():
            with self.subTest(name):
                result = self.commit(name, data)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(self.git("push", "-q", "origin", "main").returncode, 0)

    def test_message_hook(self):
        result = self.git("commit", "--allow-empty", "-qm", BAD_TEXT["phone number"])
        self.assertNotEqual(result.returncode, 0)

    def test_push_hook_reads_every_commit(self):
        self.commit("note.md", BAD_TEXT["email address"].encode(), "--no-verify")
        self.commit("note.md", b"clean again")
        self.assertNotEqual(self.git("push", "origin", "main").returncode, 0)

    def test_push_hook_reads_the_author(self):
        self.commit("note.md", b"hi", "--author", "Real Name <1+login@users.noreply.github.com>")
        self.assertNotEqual(self.git("push", "origin", "main").returncode, 0)

    def test_allowed_profile_name(self):
        address = " <1+tim-fin" + "@users.noreply.github.com>"
        self.commit("note.md", b"hi", "--author", "Tim F" + address)
        self.assertEqual(self.git("push", "origin", "main").returncode, 0)
        for other in ("Tim Other" + address, "Tim F <1+login" + "@users.noreply.github.com>"):
            with self.subTest(other):
                self.commit("note.md", other.encode()[::-1], "--author", other)
                self.assertNotEqual(self.git("push", "origin", "main").returncode, 0)
                self.git("reset", "-q", "--hard", "origin/main")

    def test_name_in_a_trailer(self):
        address = " <1+login" + "@users.noreply.github.com>"
        for name, code in (("login", 0), ("Real Name", 1)):
            with self.subTest(name):
                result = self.git("commit", "--allow-empty", "-qm", f"Hi\n\nCo-authored-by: {name}{address}")
                self.assertEqual(result.returncode, code)

    def test_push_hook_reads_a_tag(self):
        self.git("tag", "-am", BAD_TEXT["phone number"], "v1")
        self.assertNotEqual(self.git("push", "origin", "v1").returncode, 0)
        self.git("tag", "-am", "Fine", "v2")
        self.assertEqual(self.git("push", "origin", "v2").returncode, 0)
        self.git("tag", "v3", "HEAD^{tree}")
        self.assertNotEqual(self.git("push", "origin", "v3").returncode, 0)

    def test_push_hook_reads_the_branch_name(self):
        self.assertNotEqual(self.git("push", "origin", "main:for-" + "x/Zebu" + "lon").returncode, 0)

    def test_change_made_in_a_merge(self):
        self.git("switch", "-qc", "side")
        self.commit("side.md", b"side")
        self.git("switch", "-q", "main")
        self.commit("main.md", b"main")
        self.git("merge", "-q", "--no-commit", "--no-ff", "side")
        self.commit("late.md", BAD_TEXT["phone number"].encode(), "--no-verify")
        self.assertNotEqual(self.git("push", "origin", "main").returncode, 0)


if __name__ == "__main__":
    unittest.main()
