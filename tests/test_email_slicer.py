"""Tests for emailSlicer."""

import pytest

import emailSlicer
from emailSlicer import EmailParts, slice_email


def original_script(email_input: str) -> str:
    """Reproduce the original script's stdout for a given input line."""
    out = "Please enter your Email Id:\n"
    email = email_input.strip()
    if email.find("@") != -1:
        username = email[: email.index("@")]
        domain = email[email.index("@") + 1 :]
        out += f"Your username is:  {username}\n"
        out += f"Your domain is:  {domain}\n"
    else:
        out += "Please enter a valid Email Id.\n"
    return out


def test_slice_valid() -> None:
    assert slice_email("avimax37@gmail.com") == EmailParts("avimax37", "gmail.com")


def test_slice_no_at() -> None:
    assert slice_email("not-an-email") is None


def test_slice_multiple_at() -> None:
    assert slice_email("a@b@c.com") == EmailParts("a", "b@c.com")


def test_slice_empty() -> None:
    assert slice_email("") is None


def test_slice_lone_at() -> None:
    assert slice_email("@") == EmailParts("", "")


@pytest.mark.parametrize(
    "line", ["avimax37@gmail.com", "  a@b@c.com  ", "invalid", "", "@"]
)
def test_main_matches_original(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], line: str
) -> None:
    monkeypatch.setattr("builtins.input", lambda: line)
    emailSlicer.main()
    assert capsys.readouterr().out == original_script(line)
