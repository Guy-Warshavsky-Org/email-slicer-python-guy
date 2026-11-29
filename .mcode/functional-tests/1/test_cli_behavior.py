import os, subprocess, sys, pathlib
import pytest

REPO = pathlib.Path(__file__).resolve().parents[3]
TARGET = REPO / "emailSlicer.py"
ORIGIN = pathlib.Path(os.environ.get("ORIGIN_SCRIPT", "/tmp/origin_es/emailSlicer.py"))

CASES = {
    "valid": ("user@example.com\n", "HAPPY_PATH"),
    "no_at": ("userexample.com\n", "INVALID_INPUT"),
    "whitespace": ("   user@example.com \t\n", "BOUNDARY"),
    "only_whitespace": ("   \n", "BOUNDARY"),
    "multiple_at": ("a@b@c.com\n", "BOUNDARY"),
    "at_start": ("@example.com\n", "BOUNDARY"),
    "at_end": ("user@\n", "BOUNDARY"),
    "only_at": ("@\n", "BOUNDARY"),
    "eof": ("", "BOUNDARY"),
    "no_trailing_newline": ("user@example.com", "BOUNDARY"),
    "unicode": ("üser@exämple.com\n", "BOUNDARY"),
}


def run(script, stdin):
    p = subprocess.run([sys.executable, str(script)], input=stdin.encode(),
                       capture_output=True, timeout=20)
    return p.returncode, p.stdout, p.stderr


@pytest.mark.parametrize("name", CASES)
def test_cli_matches_origin(name):
    stdin = CASES[name][0]
    o = run(ORIGIN, stdin)
    t = run(TARGET, stdin)
    print(name, "origin:", o, "target:", t)
    assert t[0] == o[0]
    assert t[1] == o[1]
    # stderr: tracebacks include script path/line text; compare last line only
    assert t[2].decode().strip().splitlines()[-1:] == o[2].decode().strip().splitlines()[-1:]


def test_valid_output_exact():
    rc, out, _ = run(TARGET, "user@example.com\n")
    assert rc == 0
    assert out.decode() == "Please enter your Email Id:\nYour username is:  user\nYour domain is:  example.com\n"


def test_eof_errors():
    rc, out, err = run(TARGET, "")
    assert rc == 1 and b"EOFError" in err
