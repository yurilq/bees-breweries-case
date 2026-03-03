import luigi
from datetime import date, datetime
from pathlib import Path
import pandas as pd

from src.config import settings
from src.utils import ensure_dir, write_json, read_json
from src.ingest import fetch_all_breweries
from src.silver import to_silver_dataframe
from src.gold import aggregate_gold
from src.quality import check_silver, check_gold


class IngestBronze(luigi.Task):
    run_date = luigi.DateParameter(default=date.today())

    retries = 3
    retry_delay = 60  # seconds

    def output(self):
        """
        IMPORTANT:
        The output must be deterministic for a given run_date.
        Using a dynamic run_id in the output path breaks Luigi dependency checks.
        """
        out_dir = settings.bronze_dir / f"dt={self.run_date.isoformat()}"
        return [luigi.LocalTarget(str(out_dir / "breweries.json"))]

    def run(self):
        rows = fetch_all_breweries(settings.api_base, per_page=settings.per_page)

        out_path = Path(self.output()[0].path)
        ensure_dir(out_path.parent)
        write_json(out_path, rows)


class BuildSilver(luigi.Task):
    run_date = luigi.DateParameter(default=date.today())

    retries = 2
    retry_delay = 60

    def requires(self):
        return IngestBronze(run_date=self.run_date)

    def output(self):
        out_dir = settings.silver_dir / f"dt={self.run_date.isoformat()}"
        return [luigi.LocalTarget(str(out_dir / "_SUCCESS"))]

    def run(self):
        bronze_path = Path(self.input()[0].path)
        raw_rows = read_json(bronze_path)

        df = to_silver_dataframe(raw_rows)
        check_silver(df)

        base = settings.silver_dir / f"dt={self.run_date.isoformat()}"

        # Write partitioned parquet using folder structure: country=.../state=...
        for (country, state), part in df.groupby(["country", "state"], dropna=False):
            part_dir = base / f"country={country}" / f"state={state}"
            ensure_dir(part_dir)
            part.to_parquet(part_dir / "data.parquet", index=False)

        success_path = Path(self.output()[0].path)
        ensure_dir(success_path.parent)
        success_path.write_text("ok", encoding="utf-8")


class BuildGold(luigi.Task):
    run_date = luigi.DateParameter(default=date.today())

    retries = 2
    retry_delay = 60

    def requires(self):
        return BuildSilver(run_date=self.run_date)

    def output(self):
        out_dir = settings.gold_dir / f"dt={self.run_date.isoformat()}"
        return [luigi.LocalTarget(str(out_dir / "breweries_by_type_location.parquet"))]

    def run(self):
        silver_base = settings.silver_dir / f"dt={self.run_date.isoformat()}"
        files = list(Path(silver_base).rglob("data.parquet"))
        if not files:
            raise FileNotFoundError(f"No silver parquet files found in {silver_base}")

        dfs = [pd.read_parquet(f) for f in files]
        df_silver = pd.concat(dfs, ignore_index=True)

        gold = aggregate_gold(df_silver)
        check_gold(gold)

        out_path = Path(self.output()[0].path)
        ensure_dir(out_path.parent)
        gold.to_parquet(out_path, index=False)