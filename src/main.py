import json
import os

from parser.csv_parser import read_recruiter_csv
from parser.resume_parser import read_resume, extract_resume_details
from merger import merge_profiles
from projection import load_config, project_profile


def main():

    csv_data = read_recruiter_csv("input/recruiter.csv")

    resume_text = read_resume("input/M CHANNAVEERESHA.pdf")
    resume_data = extract_resume_details(resume_text)

    merged_profile = merge_profiles(csv_data, resume_data)

    # Choose configuration
    config = load_config("config/default.json")

    final_profile = project_profile(
        merged_profile,
        config
    )

    os.makedirs("output", exist_ok=True)

    with open(
        "output/profile.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            final_profile,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nProfile generated successfully.")
    print("Saved to output/profile.json")


if __name__ == "__main__":
    main()