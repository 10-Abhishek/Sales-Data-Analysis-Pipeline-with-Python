import pandas as pd

def load_data():
    df = pd.read_csv("data/sales.csv")
    return df


def clean_data(df):

    # remove duplicates
    df = df.drop_duplicates()

    # remove missing values
    df = df.dropna()

    # fix date
    df["Order Date"] = pd.to_datetime(df["Order Date"])

    # standardize text
    df["Category"] = df["Category"].str.title()
    df["Sub-Category"] = df["Sub-Category"].str.title()
    df["Segment"] = df["Segment"].str.title()
    df["Region"] = df["Region"].str.title()

    # remove invalid sales
    df = df[df["Sales"] > 0]

    return df


def save_cleaned_data(df):
    df.to_csv("outputs/cleaned_data.csv", index=False)