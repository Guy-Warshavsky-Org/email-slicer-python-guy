import subprocess, sys, pathlib

SCRIPT = pathlib.Path(__file__).resolve().parents[3] / "emailSlicer.py"
PROMPT = "Please enter your Email Id:\n"


def run(stdin):
    return subprocess.run([sys.executable, str(SCRIPT)], input=stdin, capture_output=True, text=True, timeout=30)


def test_valid_address():
    r = run("john.doe@example.com\n")
    assert r.returncode == 0
    assert r.stdout == PROMPT + "Your username is:  john.doe\nYour domain is:  example.com\n"


def test_no_at():
    r = run("john.doe.example.com\n")
    assert r.returncode == 0
    assert r.stdout == PROMPT + "Please enter a valid Email Id.\n"


def test_multiple_at():
    r = run("a@b@c.com\n")
    assert r.returncode == 0
    assert r.stdout == PROMPT + "Your username is:  a\nYour domain is:  b@c.com\n"


def test_whitespace_padded():
    r = run("   john@example.com \t \n")
    assert r.returncode == 0
    assert r.stdout == PROMPT + "Your username is:  john\nYour domain is:  example.com\n"


def test_empty_input():
    r = run("\n")
    assert r.returncode == 0
    assert r.stdout == PROMPT + "Please enter a valid Email Id.\n"
