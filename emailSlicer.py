"""Email slicer: split an email address into its username and domain.

Reads an email address from standard input and prints the part before the
first ``@`` as the username and everything after it as the domain.
"""

from typing import NamedTuple


class EmailParts(NamedTuple):
    """The username and domain parts of an email address.

    Attributes:
        username: Text before the first ``@``.
        domain: Text after the first ``@``; may itself contain ``@``.
    """

    username: str
    domain: str


def slice_email(email: str) -> EmailParts | None:
    """Split an email address on its first ``@``.

    An address is considered valid if it contains at least one ``@``. Only the
    first ``@`` splits the address, so any further ``@`` stays in the domain.
    Empty parts are allowed, e.g. ``"@"`` yields an empty username and domain.

    Args:
        email: The email address to split. Surrounding whitespace is not
            removed here.

    Returns:
        The username and domain, or ``None`` if ``email`` contains no ``@``.
    """
    index = email.find("@")
    if index == -1:
        return None
    return EmailParts(email[:index], email[index + 1:])


def main() -> None:
    """Prompt for an email address and print its username and domain.

    Prints ``Please enter a valid Email Id.`` if the input has no ``@``.
    """
    print("Please enter your Email Id:")
    email = input().strip()

    parts = slice_email(email)
    if parts is None:
        print("Please enter a valid Email Id.")
        return
    username, domain = parts
    print("Your username is: ", username)
    print("Your domain is: ", domain)


if __name__ == "__main__":
    main()
