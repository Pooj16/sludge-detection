import os, json

def load_samples(base_path="data/raw"):
    samples = []

    for root, _, files in os.walk(os.path.join(base_path, "video")):
        for f in files:
            if f.endswith(".json"):
                with open(os.path.join(root, f)) as fp:
                    meta = json.load(fp)

                vid = meta["video_id"]
                label = 1 if meta["is_sludge"] else 0

                sample = {
                    "video": os.path.join(base_path, "video", meta["relative_path"]),
                    "audio": os.path.join(base_path, "audio", vid + ".wav"),
                    "text": os.path.join(base_path, "text", vid + ".json"),
                    "label": label
                }
                samples.append(sample)

    return samples