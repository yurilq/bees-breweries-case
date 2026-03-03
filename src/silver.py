import pandas as pd

REQUIRED_COLS = [
    "id", "name", "brewery_type", "country", "state", "city",
    "longitude", "latitude"
]

def to_silver_dataframe(raw_rows: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(raw_rows)

    # Ensure columns exist
    for c in REQUIRED_COLS:
        if c not in df.columns:
            df[c] = None

    df = df[REQUIRED_COLS].copy()

    # Normalize types and location fields (avoid null partitions)
    df["id"] = df["id"].astype("string")
    for c in ["country", "state", "city", "brewery_type"]:
        df[c] = df[c].astype("string").fillna("unknown")
        df[c] = df[c].str.strip().replace("", "unknown")

    # Optional: coordinates as float
    for c in ["longitude", "latitude"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")

    return df