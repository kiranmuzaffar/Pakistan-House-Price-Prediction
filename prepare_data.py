"""
Download the Zameen.com 2022 property data and save the columns this project uses.

Run once before opening the notebook:
    python prepare_data.py

The raw data comes from https://github.com/huzefakhan/Realstate-Data-set-2022-Zameen.com
(listings scraped from Zameen.com in 2022). It is a RAR archive, so this script
needs the unrar-cffi package (it is in requirements.txt).
"""

import io
import sys
import urllib.request
from pathlib import Path

import pandas as pd
from unrar.cffi import rarfile

RAR_URL = (
    "https://github.com/huzefakhan/Realstate-Data-set-2022-Zameen.com/"
    "raw/main/Zameen%20Data%20Set.rar"
)
DETAILS_FILE = "property_details_202209130130.csv"
OUT_PATH = Path("data/zameen_houses.csv")

COLUMNS = [
    "property_id", "city", "location", "latitude", "longitude",
    "bedrooms", "baths", "area", "price", "_purpose", "date_added",
]


def main():
    # Optional: pass a local path to the .rar if you already downloaded it
    if len(sys.argv) > 1:
        rar_path = sys.argv[1]
    else:
        rar_path = Path("data/zameen.rar")
        rar_path.parent.mkdir(exist_ok=True)
        if not rar_path.exists():
            print("Downloading the dataset (about 11 MB)...")
            urllib.request.urlretrieve(RAR_URL, rar_path)

    archive = rarfile.RarFile(str(rar_path))
    raw = archive.read(DETAILS_FILE)
    df = pd.read_csv(io.BytesIO(raw), usecols=COLUMNS)
    df = df.rename(columns={"_purpose": "purpose"})

    OUT_PATH.parent.mkdir(exist_ok=True)
    df.to_csv(OUT_PATH, index=False)
    print(f"Saved {len(df):,} listings to {OUT_PATH}")


if __name__ == "__main__":
    main()
