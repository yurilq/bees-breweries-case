from src.silver import to_silver_dataframe

def test_silver_normalizes_location():
    raw = [{"id": 1, "name": "A", "brewery_type": None, "country": "", "state": None, "city": "  "}]
    df = to_silver_dataframe(raw)
    assert df.loc[0, "brewery_type"] == "unknown"
    assert df.loc[0, "country"] == "unknown"
    assert df.loc[0, "state"] == "unknown"
    assert df.loc[0, "city"] == "unknown"