from __future__ import annotations

from pathlib import Path
from typing import Optional

import pandas as pd


class BedDataLoader:
    def __init__(self, excel_path: Path) -> None:
        self.excel_path = Path(excel_path)
        self._cache: Optional[pd.DataFrame] = None

    def load(self) -> pd.DataFrame:
        if self._cache is None:
            df = pd.read_excel(self.excel_path)
            # Ensure expected columns exist and types are correct
            numeric_cols = ["total_beds", "occupied_beds", "available_beds", "occupancy_rate"]
            for col in numeric_cols:
                if col in df.columns:
                    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
            self._cache = df
        return self._cache.copy()

    def agg_by_hospital(self) -> pd.DataFrame:
        df = self.load()
        grouped = (
            df.groupby(["hospital_id", "hospital_name"], as_index=False)
            .agg({
                "total_beds": "sum",
                "occupied_beds": "sum",
                "available_beds": "sum",
            })
        )
        grouped["occupancy_rate"] = (grouped["occupied_beds"] / grouped["total_beds"].replace(0, pd.NA) * 100).fillna(0)
        return grouped

    def agg_by_department(self) -> pd.DataFrame:
        df = self.load()
        grouped = (
            df.groupby(["department_id", "department_name"], as_index=False)
            .agg({
                "total_beds": "sum",
                "occupied_beds": "sum",
                "available_beds": "sum",
            })
        )
        grouped["occupancy_rate"] = (grouped["occupied_beds"] / grouped["total_beds"].replace(0, pd.NA) * 100).fillna(0)
        return grouped
