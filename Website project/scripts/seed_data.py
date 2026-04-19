import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app import create_app
from app.db import upsert_opportunity, upsert_source


def load_json(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def main():
    app = create_app()
    with app.app_context():
        source_map = {}
        for source in load_json("sources.json"):
            source_map[source["key"]] = upsert_source(source)

        for opportunity in load_json("opportunities.json"):
            key = opportunity.pop("source_key")
            opportunity["source_id"] = source_map[key]
            upsert_opportunity(opportunity)

    print("Seed complete.")


if __name__ == "__main__":
    main()
