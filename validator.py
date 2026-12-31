def is_valid_username(username: str) -> bool:
    """Check that a username has 3–20 letters or numbers."""
    if not isinstance(username, str):
        return False
    cleaned = username.strip()
    return 3 <= len(cleaned) <= 20 and cleaned.isalnum()


def is_valid_email(email: str) -> bool:
    """Check the basic structure of an email address."""
    if not isinstance(email, str):
        return False

    cleaned = email.strip()
    if not cleaned or any(char.isspace() for char in cleaned):
        return False
    if cleaned.count("@") != 1:
        return False

    local_part, domain = cleaned.split("@")
    if not local_part or not domain:
        return False

    return (
        "." in domain
        and not domain.startswith(".")
        and not domain.endswith(".")
    )
