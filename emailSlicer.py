def slice_email(email: str) -> tuple[str, str] | None:
    """Split an email at the first "@" into (username, domain); None if no "@"."""
    if email.find("@") != -1:
        username = email[:email.index("@")]     # username value = from 0 to index < @
        domain = email[email.index("@") + 1:]   # domain value = from index > @ to end
        return username, domain
    return None


def main() -> None:
    print("Please enter your Email Id:")
    email = input().strip()

    result = slice_email(email)
    if result is not None:
        username, domain = result
        print("Your username is: ", username)
        print("Your domain is: ", domain)
    else:
        print("Please enter a valid Email Id.")

    # if email contains @ then valid email id otherwise invalid email id


if __name__ == "__main__":
    main()
