import os
import json
import yt_dlp

DATA_PATH = "data/raw"

def download_videos():
    video_json_dir = os.path.join(DATA_PATH, "video")
    output_dir = os.path.join(DATA_PATH, "video_files")

    os.makedirs(output_dir, exist_ok=True)

    for root, _, files in os.walk(video_json_dir):
        for file in files:
            if file.endswith(".json"):
                json_path = os.path.join(root, file)

                try:
                    with open(json_path, "r") as f:
                        meta = json.load(f)

                    url = meta["link"]
                    video_id = meta["video_id"]

                    output_path = os.path.join(output_dir, f"{video_id}.mp4")

                    if os.path.exists(output_path):
                        print(f"Already exists: {video_id}")
                        continue

                    ydl_opts = {
                        'format': 'mp4',
                        'outtmpl': output_path
                    }

                    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                        ydl.download([url])

                    print(f"Downloaded: {video_id}")

                except Exception as e:
                    print(f"Error: {json_path} → {e}")