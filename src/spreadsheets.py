import pandas as pd
from pathlib import Path


def load_metadata(metadata_file):

    metadata_file = Path(metadata_file)

    if not metadata_file.exists():
        raise FileNotFoundError("Metadata spreadsheet not found.")

    dataframe = pd.read_excel(metadata_file, dtype=str)

    dataframe = dataframe.iloc[:, 0:3]

    dataframe.columns = [
        "video_number",
        "title",
        "description"
    ]

    dataframe = dataframe.dropna(how="all")

    dataframe = dataframe[
        dataframe["title"].notna()
    ]

    dataframe = dataframe[
        dataframe["title"].str.strip() != ""
    ]

    dataframe = dataframe.reset_index(drop=True)

    return dataframe


def save_metadata(dataframe, metadata_file):

    dataframe.to_excel(metadata_file, index=False)