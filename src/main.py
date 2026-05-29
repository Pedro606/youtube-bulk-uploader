import logging
import os

from dotenv import load_dotenv

from auth import authenticate_youtube
from uploader import (
    get_sorted_videos,
    upload_video
)
from spreadsheet import (
    load_metadata,
    save_metadata
)

load_dotenv()

VIDEO_DIRECTORY = os.getenv("VIDEO_DIRECTORY")
METADATA_FILE = os.getenv("METADATA_FILE")

logging.basicConfig(
    filename="logs/upload.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_pipeline():

    youtube = authenticate_youtube()

    videos = get_sorted_videos(
        VIDEO_DIRECTORY
    )

    for video in videos:

        metadata = load_metadata(
            METADATA_FILE
        )

        if len(metadata) == 0:

            print("Metadata spreadsheet is empty.")
            break

        row = metadata.iloc[-1]

        upload_video(
            youtube=youtube,
            video_path=video,
            title=row["title"],
            description=row["description"]
        )

        metadata = metadata.iloc[:-1]

        save_metadata(
            metadata,
            METADATA_FILE
        )

        print("Metadata row removed.")


if __name__ == "__main__":
    run_pipeline()