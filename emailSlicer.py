"""Email Slicer: split an email address into its username and domain.

Run ``python emailSlicer.py`` and enter an email address when prompted.
"""

from typing import NamedTuple


class EmailParts(NamedTuple):
    """The result of slicing an email address.

    Attributes:
        username: Everything before the first ``@``.
        domain: Everything after the first ``@``; may itself contain ``@``.
    """

    username: str
    domain: str


def slice_email(email: str) -> EmailParts | None:
    """Split an email address on its first ``@``.

    Only the first ``@`` is used as the separator, so any further ``@``
    characters remain part of the domain. A lone ``@`` is considered valid
    and yields an empty username and domain, matching the original script.

    Args:
        email: The (already stripped) email address to split.

    Returns:
        An ``EmailParts`` with the username and domain, or ``None`` if the
        address contains no ``@``.
    """
    index = email.find("@")
    if index == -1:
        return None
    return EmailParts(username=email[:index], domain=email[index + 1:])


def main() -> None:
    """Prompt for an email address and print its username and domain.

    Prints ``Please enter a valid Email Id.`` when the input has no ``@``.
    """
    print("Please enter your Email Id:")
    email = input().strip()
    parts = slice_email(email)
    if parts is not None:
        username, domain = parts
        print("Your username is: ", username)
        print("Your domain is: ", domain)
    else:
        print("Please enter a valid Email Id.")


if __name__ == "__main__":
    main()
