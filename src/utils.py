import re
import pandas as pd


def extract_video_number(filename):

    match = re.search(r"_(\d+)", filename)

    return int(match.group(1)) if match else -1


def clean_text(text):

    if pd.isna(text):
        return ""

    text = str(text).strip()

    text = text.replace("\u200b", "")
    text = text.replace("\xa0", " ")

    return text