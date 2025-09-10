#!/usr/bin/env python3

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Dict

from flask import Flask, jsonify, render_template

from data_loader import BedDataLoader


BASE_DIR = Path(__file__).parent
EXCEL_PATH = BASE_DIR / "hospital_bed_usage_data.xlsx"

app = Flask(__name__, template_folder=str(BASE_DIR / "templates"), static_folder=str(BASE_DIR / "static"))
loader = BedDataLoader(excel_path=EXCEL_PATH)


@app.route("/")
def index() -> str:
    return render_template("index.html")


@app.route("/api/summary")
def api_summary() -> Any:
    df = loader.load()
    total_beds = int(df["total_beds"].sum())
    occupied_beds = int(df["occupied_beds"].sum())
    available_beds = int(df["available_beds"].sum())
    occupancy_rate = round(100.0 * occupied_beds / total_beds, 2) if total_beds else 0.0
    return jsonify({
        "total_beds": total_beds,
        "occupied_beds": occupied_beds,
        "available_beds": available_beds,
        "occupancy_rate": occupancy_rate,
    })


@app.route("/api/occupancy_by_hospital")
def api_occupancy_by_hospital() -> Any:
    agg = loader.agg_by_hospital()
    agg = agg.sort_values("occupancy_rate", ascending=False)
    data = {
        "hospitals": agg["hospital_name"].tolist(),
        "occupancy_rate": [round(v, 2) for v in agg["occupancy_rate"].tolist()],
        "available_beds": [int(v) for v in agg["available_beds"].tolist()],
    }
    return jsonify(data)


@app.route("/api/occupancy_by_department")
def api_occupancy_by_department() -> Any:
    agg = loader.agg_by_department()
    agg = agg.sort_values("occupancy_rate", ascending=False)
    data = {
        "departments": agg["department_name"].tolist(),
        "occupancy_rate": [round(v, 2) for v in agg["occupancy_rate"].tolist()],
    }
    return jsonify(data)


@app.route("/api/free_beds_by_hospital")
def api_free_beds_by_hospital() -> Any:
    agg = loader.agg_by_hospital()
    agg = agg.sort_values("available_beds", ascending=False)
    data = {
        "hospitals": agg["hospital_name"].tolist(),
        "available_beds": [int(v) for v in agg["available_beds"].tolist()],
    }
    return jsonify(data)


@app.route("/api/bed_distribution_by_department")
def api_bed_distribution_by_department() -> Any:
    agg = loader.agg_by_department()
    agg = agg.sort_values("total_beds", ascending=False)
    series = [
        {"name": row["department_name"], "value": int(row["total_beds"])}
        for _, row in agg.iterrows()
    ]
    return jsonify({"series": series})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=True)
