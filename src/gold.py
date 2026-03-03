import pandas as pd

def aggregate_gold(df_silver: pd.DataFrame) -> pd.DataFrame:
    agg = (
        df_silver
        .groupby(["country", "state", "brewery_type"], dropna=False)
        .size()
        .reset_index(name="qty")
        .sort_values(["country", "state", "brewery_type"])
        .reset_index(drop=True)
    )
    return agg