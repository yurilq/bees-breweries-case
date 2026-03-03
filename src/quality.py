import pandas as pd

def check_silver(df: pd.DataFrame) -> None:
    if df.empty:
        raise ValueError("Silver is empty (no rows).")
    if df["id"].isna().any():
        raise ValueError("Silver has null ids.")
    # basic duplicate check
    if df["id"].duplicated().any():
        # not necessarily wrong for this API, but good to flag
        raise ValueError("Silver has duplicated ids.")

def check_gold(df: pd.DataFrame) -> None:
    if df.empty:
        raise ValueError("Gold is empty (no rows).")
    if (df["qty"] <= 0).any():
        raise ValueError("Gold has non-positive qty.")