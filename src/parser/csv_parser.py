import pandas as pd


def read_recruiter_csv(file_path):
    """
    Reads recruiter CSV and returns a dictionary.
    """

    df = pd.read_csv(file_path)

    if df.empty:
        return None

    return df.iloc[0].to_dict()


if __name__ == "__main__":
    data = read_recruiter_csv("input/recruiter.csv")
    print(data)