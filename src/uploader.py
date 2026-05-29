import logging
import os
from pathlib import Path

from dotenv import load_dotenv

from googleapiclient.http import MediaFileUpload

from utils import clean_text, extract_video_number

load_dotenv()

CATEGORY_ID = os.getenv("YOUTUBE_CATEGORY_ID")
PRIVACY_STATUS = os.getenv("YOUTUBE_PRIVACY_STATUS")

logging.basicConfig(
    filename="logs/upload.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def get_sorted_videos(video_directory):

    videos = list(Path(video_directory).glob("*.mp4"))

    if not videos:
        raise RuntimeError("No MP4 videos found.")

    videos = sorted(
        videos,
        key=lambda x: extract_video_number(x.stem),
        reverse=True
    )

    return videos


def upload_video(
    youtube,
    video_path,
    title,
    description
):

    title = clean_text(title)
    description = clean_text(description)

    body = {
        "snippet": {
            "title": title[:100],
            "description": description,
            "categoryId": CATEGORY_ID
        },
        "status": {
            "privacyStatus": PRIVACY_STATUS
        }
    }

    media = MediaFileUpload(
        str(video_path),
        resumable=True
    )

    request = youtube.videos().insert(
        part="snippet,status",
        body=body,
        media_body=media
    )

    print(f"Uploading: {video_path.name}")

    response = None

    while response is None:
        _, response = request.next_chunk()

    logging.info(
        f"Upload completed: {video_path.name}"
    )

    print(f"Upload completed: {response['id']}")