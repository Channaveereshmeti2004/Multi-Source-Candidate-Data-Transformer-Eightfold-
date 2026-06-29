import json


def load_config(config_path):
    """
    Load projection configuration.
    """

    with open(config_path, "r", encoding="utf-8") as file:
        return json.load(file)


def project_profile(profile, config):
    """
    Apply field selection and field renaming.
    """

    projected = {}

    fields = config.get("fields", [])

    rename = config.get("rename", {})

    for field in fields:

        if field not in profile:
            continue

        new_name = rename.get(field, field)

        projected[new_name] = profile[field]

    return projected