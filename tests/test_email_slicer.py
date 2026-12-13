import pytest

from emailSlicer import main, slice_email


def test_slice_normal_address() -> None:
    assert slice_email("avimax37@gmail.com") == ("avimax37", "gmail.com")


def test_slice_no_at() -> None:
    assert slice_email("avimax37.gmail.com") is None


def test_slice_multiple_at() -> None:
    assert slice_email("a@b@c.com") == ("a", "b@c.com")


def test_slice_empty_string() -> None:
    assert slice_email("") is None


def test_slice_leading_at() -> None:
    assert slice_email("@gmail.com") == ("", "gmail.com")


def test_slice_trailing_at() -> None:
    assert slice_email("user@") == ("user", "")


def test_main_valid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "avimax37@gmail.com")
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\n"
        "Your username is:  avimax37\n"
        "Your domain is:  gmail.com\n"
    )


def test_main_invalid(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "not-an-email")
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\nPlease enter a valid Email Id.\n"
    )


def test_main_strips_whitespace(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("builtins.input", lambda: "  user@example.org \t")
    main()
    assert capsys.readouterr().out == (
        "Please enter your Email Id:\n"
        "Your username is:  user\n"
        "Your domain is:  example.org\n"
    )
