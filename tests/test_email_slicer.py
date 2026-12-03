import pytest

import emailSlicer


def test_valid_email() -> None:
    assert emailSlicer.slice_email("avimax37@gmail.com") == ("avimax37", "gmail.com")


def test_multiple_at_splits_at_first() -> None:
    assert emailSlicer.slice_email("a@b@c.com") == ("a", "b@c.com")


def test_missing_at_returns_none() -> None:
    assert emailSlicer.slice_email("avimax37.gmail.com") is None


def test_empty_input_returns_none() -> None:
    assert emailSlicer.slice_email("") is None


def test_at_at_start_gives_empty_username() -> None:
    assert emailSlicer.slice_email("@gmail.com") == ("", "gmail.com")


def test_at_at_end_gives_empty_domain() -> None:
    assert emailSlicer.slice_email("user@") == ("user", "")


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
    monkeypatch.setattr("builtins.input", lambda: "not-an-email")
    emailSlicer.main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\n"
        "Please enter a valid Email Id.\n"
    )
