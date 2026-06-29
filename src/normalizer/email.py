def normalize_email(email):
    """
    Normalize email addresses.
    """

    if email is None:
        return None

    return str(email).strip().lower()