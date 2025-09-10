#!/usr/bin/env python3

import sys
from pathlib import Path
from typing import Optional

import pandas as pd


def resolve_excel_path(cli_arg: Optional[str]) -> Path:
    """Determine the Excel file path from CLI or use workspace default."""
    if cli_arg:
        return Path(cli_arg).expanduser().resolve()
    # Default to the file in this workspace
    return Path(__file__).parent.joinpath("hospital_bed_usage_data.xlsx").resolve()


def read_first_twenty_rows(excel_path: Path) -> pd.DataFrame:
    """Read the first 20 rows from the given Excel file."""
    if not excel_path.exists():
        raise FileNotFoundError(f"Excel file not found: {excel_path}")
    df = pd.read_excel(excel_path, nrows=20)
    return df


def main() -> int:
    try:
        excel_path = resolve_excel_path(sys.argv[1] if len(sys.argv) > 1 else None)
        df = read_first_twenty_rows(excel_path)
        print(df.to_string(index=False))
        return 0
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
