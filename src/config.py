from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Settings:
    base_dir: Path = Path(__file__).resolve().parents[1]
    data_dir: Path = base_dir / "data"
    bronze_dir: Path = data_dir / "bronze" / "breweries"
    silver_dir: Path = data_dir / "silver" / "breweries"
    gold_dir: Path = data_dir / "gold" / "breweries_agg"

    api_base: str = "https://api.openbrewerydb.org/v1/breweries"
    per_page: int = 200

settings = Settings()