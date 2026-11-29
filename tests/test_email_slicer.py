"""Characterization tests: baseline stdout/exit codes captured from the unmodified script."""
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "emailSlicer.py"
PROMPT = "Please enter your Email Id:\n"
INVALID = PROMPT + "Please enter a valid Email Id.\n"


def run(stdin: str) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, str(SCRIPT)], input=stdin.encode(), capture_output=True
    )


def valid(username: str, domain: str) -> bytes:
    # print("...: ", x) emits two spaces before the value.
    return f"{PROMPT}Your username is:  {username}\nYour domain is:  {domain}\n".encode()


CASES = [
    ("valid", "user@example.com\n", valid("user", "example.com")),
    ("no_at", "userexample.com\n", INVALID.encode()),
    ("whitespace", "  user@example.com  \n", valid("user", "example.com")),
    ("multiple_at", "a@b@c.com\n", valid("a", "b@c.com")),
    ("at_start", "@example.com\n", valid("", "example.com")),
    ("at_end", "user@\n", valid("user", "")),
    ("empty_line", "\n", INVALID.encode()),
]


@pytest.mark.parametrize("stdin,expected", [c[1:] for c in CASES], ids=[c[0] for c in CASES])
def test_output_and_exit_code(stdin: str, expected: bytes) -> None:
    result = run(stdin)
    assert result.stdout == expected
    assert result.returncode == 0


def test_eof_exits_nonzero() -> None:
    result = run("")
    assert result.returncode == 1
    assert result.stdout == PROMPT.encode()
