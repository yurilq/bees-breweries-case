import time
import requests

def fetch_all_breweries(api_base: str, per_page: int = 200, max_pages: int = 10_000, timeout: int = 30):
    """
    Fetch all breweries from Open Brewery DB with pagination.
    Retries basic transient errors (429/5xx) with exponential backoff.
    """
    session = requests.Session()
    all_rows = []
    page = 1

    while page <= max_pages:
        params = {"per_page": per_page, "page": page}
        backoff = 1.0
        for attempt in range(1, 6):
            resp = session.get(api_base, params=params, timeout=timeout)
            if resp.status_code == 200:
                rows = resp.json()
                if not rows:
                    return all_rows
                all_rows.extend(rows)
                break

            if resp.status_code in (429,) or 500 <= resp.status_code < 600:
                time.sleep(backoff)
                backoff *= 2
                continue

            resp.raise_for_status()

        page += 1

    return all_rows