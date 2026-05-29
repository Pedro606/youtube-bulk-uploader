# YouTube Bulk Uploader 🎬

Professional Python automation pipeline for bulk uploading videos to YouTube using metadata spreadsheets.

---

## Features

- Bulk YouTube uploads
- OAuth2 authentication
- Automatic metadata handling
- Spreadsheet integration
- Upload ordering
- Logging system
- Modular architecture
- Secure credential management

---

## Project Structure

```text
youtube-bulk-uploader/
├── src/
├── data/
├── credentials/
├── logs/
├── .env
├── requirements.txt
└── README.md
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Google Cloud Setup

1. Create a Google Cloud project
2. Enable YouTube Data API v3
3. Create OAuth credentials
4. Download `client_secret.json`
5. Place it inside:

```text
credentials/
```

---

## Metadata Spreadsheet

The spreadsheet must contain:

| video_number | title | description |
|---|---|---|

Example:

| 1 | My Video Title | Video description here |

Save as:

```text
data/metadata/details.xlsx
```

---

## Video Files

Place `.mp4` files inside:

```text
data/videos/
```

Example:

```text
video_1.mp4
video_2.mp4
video_3.mp4
```

---

## Usage

```bash
python src/main.py
```

---

## Technologies

- Python
- YouTube Data API
- Pandas
- OAuth2
- OpenPyXL

---

## Future Improvements

- Thumbnail upload
- Scheduled publishing
- Multi-channel support
- Retry queue system
- GUI dashboard
- Docker support

---

## License

MIT
