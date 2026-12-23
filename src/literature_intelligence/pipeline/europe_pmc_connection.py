from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from literature_intelligence.collectors.europe_pmc import EuropePMCClient


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Check Europe PMC API connectivity without searching literature."
    )
    parser.add_argument(
        "--sources-config",
        type=Path,
        default=Path("config/sources.v1.json"),
    )
    args = parser.parse_args()
    config = json.loads(args.sources_config.read_text(encoding="utf-8"))
    source = config["sources"]["europe_pmc"]
    if not source.get("connection_enabled", False):
        raise SystemExit("Europe PMC connection is disabled in the source configuration")
    result = EuropePMCClient(
        base_url=source["base_url"],
        timeout_seconds=15,
        max_attempts=2,
    ).health_check(retrieval_enabled=source.get("retrieval_enabled", False))
    print(json.dumps(asdict(result), ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
