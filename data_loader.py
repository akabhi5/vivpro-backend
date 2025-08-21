import json


def load_songs(filepath="songs.json"):
    with open(filepath, "r") as f:
        raw_data = json.load(f)

    records = []
    rows = len(raw_data["id"])

    for i in range(rows):
        row = {col: raw_data[col][str(i)] for col in raw_data}
        row["rating"] = None
        records.append(row)

    return records
