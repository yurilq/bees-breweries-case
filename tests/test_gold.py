import pandas as pd
from src.gold import aggregate_gold

def test_gold_aggregation_counts():
    df = pd.DataFrame([
        {"country": "US", "state": "CA", "brewery_type": "micro"},
        {"country": "US", "state": "CA", "brewery_type": "micro"},
        {"country": "US", "state": "CA", "brewery_type": "regional"},
    ])
    gold = aggregate_gold(df)
    micro = gold[(gold.country=="US") & (gold.state=="CA") & (gold.brewery_type=="micro")]["qty"].iloc[0]
    assert micro == 2