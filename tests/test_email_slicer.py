"""Tests for emailSlicer."""

import pytest

import emailSlicer
from emailSlicer import EmailParts, slice_email


def test_slice_valid_address() -> None:
    assert slice_email("avimax37@gmail.com") == EmailParts("avimax37", "gmail.com")


def test_slice_no_at() -> None:
    assert slice_email("not-an-email") is None


def test_slice_multiple_at_keeps_remainder_in_domain() -> None:
    assert slice_email("a@b@c.com") == EmailParts("a", "b@c.com")


def test_slice_empty_string() -> None:
    assert slice_email("") is None


def test_slice_lone_at_is_valid() -> None:
    assert slice_email("@") == EmailParts("", "")


def test_main_valid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "  avimax37@gmail.com  ")
    emailSlicer.main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\n"
        "Your username is:  avimax37\n"
        "Your domain is:  gmail.com\n"
    )


def test_main_invalid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "nope")
    emailSlicer.main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\nPlease enter a valid Email Id.\n"
    )
