import phonenumbers


def normalize_phone(phone):
    """
    Normalize phone numbers into E.164 format.
    Example:
        8310957949      -> +918310957949
        +91 8310957949  -> +918310957949
    """

    if phone is None:
        return None

    phone = str(phone).strip()

    try:
        parsed = phonenumbers.parse(phone, "IN")

        if phonenumbers.is_valid_number(parsed):
            return phonenumbers.format_number(
                parsed,
                phonenumbers.PhoneNumberFormat.E164
            )

    except Exception:
        pass

    return phone


# Test the module
if __name__ == "__main__":
    print(normalize_phone("8310957949"))
    print(normalize_phone("+91 8310957949"))