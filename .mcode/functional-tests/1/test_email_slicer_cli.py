import os, subprocess, sys, pathlib
import pytest

REPO = pathlib.Path(__file__).resolve().parents[3]
SCRIPT = os.environ.get("SLICER_SCRIPT", str(REPO / "emailSlicer.py"))


def run(stdin):
    p = subprocess.run([sys.executable, SCRIPT], input=stdin, capture_output=True, text=True, timeout=30)
    return p.returncode, p.stdout


class TestCli:
    def test_valid_email(self):
        rc, out = run("john.doe@gmail.com\n")
        assert rc == 0
        assert out == "Please enter your Email Id:\nYour username is:  john.doe\nYour domain is:  gmail.com\n"

    def test_invalid_email(self):
        rc, out = run("not-an-email\n")
        assert rc == 0
        assert out == "Please enter your Email Id:\nPlease enter a valid Email Id.\n"

    def test_multiple_at_splits_first(self):
        rc, out = run("a@b@c\n")
        assert rc == 0 and "Your username is:  a\n" in out and "Your domain is:  b@c\n" in out

    def test_empty_line_invalid(self):
        rc, out = run("\n")
        assert rc == 0 and "Please enter a valid Email Id." in out

    def test_whitespace_stripped(self):
        rc, out = run("  u@d.org  \n")
        assert "Your username is:  u\n" in out and "Your domain is:  d.org\n" in out

    def test_leading_at_empty_username(self):
        rc, out = run("@x\n")
        assert rc == 0 and out.endswith("Your username is:  \nYour domain is:  x\n")

    def test_trailing_at_empty_domain(self):
        rc, out = run("x@\n")
        assert rc == 0 and out.endswith("Your username is:  x\nYour domain is:  \n")

    def test_no_stdin_eof_fails(self):
        rc, out = run("")
        assert rc != 0 and out == "Please enter your Email Id:\n"
