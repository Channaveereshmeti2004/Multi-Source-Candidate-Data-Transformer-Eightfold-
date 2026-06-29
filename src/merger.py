from normalizer.phone import normalize_phone
from normalizer.email import normalize_email
from normalizer.url import normalize_url


def merge_profiles(csv_data, resume_data):
    """
    Merge recruiter CSV and resume into one canonical profile.
    Applies normalization before comparison.
    """

    # -----------------------------
    # Normalize Phone Numbers
    # -----------------------------
    if "phone" in csv_data:
        csv_data["phone"] = normalize_phone(csv_data["phone"])

    if "phone" in resume_data:
        resume_data["phone"] = normalize_phone(resume_data["phone"])

    # -----------------------------
    # Normalize Emails
    # -----------------------------
    if "email" in csv_data:
        csv_data["email"] = normalize_email(csv_data["email"])

    if "email" in resume_data:
        resume_data["email"] = normalize_email(resume_data["email"])

    # -----------------------------
    # Normalize URLs
    # -----------------------------
    for field in ["linkedin", "github", "portfolio"]:

        if field in csv_data:
            csv_data[field] = normalize_url(csv_data[field])

        if field in resume_data:
            resume_data[field] = normalize_url(resume_data[field])

    merged = {}

    # Get all unique keys
    all_keys = set(csv_data.keys()) | set(resume_data.keys())

    for key in all_keys:

        csv_value = csv_data.get(key)
        resume_value = resume_data.get(key)

        # Same value exists in both sources
        if csv_value == resume_value and csv_value is not None:

            merged[key] = {
                "value": csv_value,
                "source": ["Recruiter CSV", "Resume"],
                "confidence": 1.0
            }

        # Value exists only in Resume
        elif csv_value is None:

            merged[key] = {
                "value": resume_value,
                "source": ["Resume"],
                "confidence": 0.90
            }

        # Value exists only in CSV
        elif resume_value is None:

            merged[key] = {
                "value": csv_value,
                "source": ["Recruiter CSV"],
                "confidence": 0.90
            }

        # Conflict between sources
        else:

            # Prefer Resume value
            merged[key] = {
                "value": resume_value,
                "csv_value": csv_value,
                "source": ["Recruiter CSV", "Resume"],
                "confidence": 0.75
            }

    return merged