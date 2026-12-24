"""
AeroCargo YieldPulse RM Suite — Master ETL and QA Pipeline Orchestrator
Author: Muhammad Asgher | Commercial Aviation and Revenue Intelligence
Purpose: Executes end-to-end synthetic data generation, OBPL and overbooking
         optimization, strict Star Schema QA assertions, and CSV export to
         data/processed/ for SQL ingestion and Power BI modeling.
"""

import csv
from pathlib import Path

from src.config import PROCESSED_DATA_DIR, RAW_DATA_DIR, RM_CALIBRATION_TARGETS, SCHEMA_COLUMNS
from src.generate_data import build_dimension_tables, generate_raw_portfolio_data
from src.optimization_engine import optimize_portfolio_capacity


def write_table_to_csv(records: list[dict], columns: list[str], output_path: Path) -> None:
    """Writes a validated Star Schema table to UTF-8 CSV with exact column ordering."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open(mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=columns, extrasaction="raise")
        writer.writeheader()
        writer.writerows(records)


def run_qa_assertions(
    dim_route: list[dict],
    dim_fleet: list[dict],
    dim_product: list[dict],
    fact_flights: list[dict],
    fact_shipments: list[dict],
    kpis: dict,
) -> None:
    """Enforces strict referential integrity, schema compliance, and KPI guardrails."""
    assert len(dim_route) == RM_CALIBRATION_TARGETS["expected_routes"], "Route count mismatch"
    assert len(fact_flights) == RM_CALIBRATION_TARGETS["expected_total_legs"], "Flight leg count mismatch"
    assert len(fact_shipments) > 45000, "Shipment volume below minimum threshold"

    valid_routes = {r["route_id"] for r in dim_route}
    valid_fleet = {f["aircraft_code"] for f in dim_fleet}
    valid_products = {p["product_code"] for p in dim_product}
    valid_legs = {f["flight_leg_id"] for f in fact_flights}

    for leg in fact_flights:
        assert leg["route_id"] in valid_routes, f"Orphan route_id: {leg['route_id']}"
        assert leg["aircraft_code"] in valid_fleet, f"Orphan aircraft_code: {leg['aircraft_code']}"
        assert leg["uplifted_chargeable_kg"] >= 0, "Negative uplifted weight detected"
        assert leg["gross_revenue_usd"] >= 0, "Negative revenue detected"

    for awb in fact_shipments:
        assert awb["flight_leg_id"] in valid_legs, f"Orphan flight_leg_id: {awb['flight_leg_id']}"
        assert awb["product_code"] in valid_products, f"Orphan product_code: {awb['product_code']}"

    assert kpis["offload_rate_pct"] <= RM_CALIBRATION_TARGETS["max_offload_ceiling_pct"], (
        f"Offload rate {kpis['offload_rate_pct']}% exceeded ceiling"
    )
    assert kpis["load_factor_pct"] > RM_CALIBRATION_TARGETS["baseline_load_factor_pct"], (
        "Optimized load factor failed to beat baseline"
    )


def main() -> None:
    """Executes the complete AeroCargo YieldPulse RM Suite ETL pipeline."""
    print("=" * 76)
    print("AEROCARGO YIELDPULSE RM SUITE — MASTER ETL PIPELINE EXECUTION")
    print("=" * 76)

    dim_route, dim_fleet, dim_product = build_dimension_tables()
    raw_flights, raw_shipments = generate_raw_portfolio_data()

    write_table_to_csv(raw_flights, list(raw_flights[0].keys()), RAW_DATA_DIR / "raw_flight_schedule.csv")
    write_table_to_csv(raw_shipments, list(raw_shipments[0].keys()), RAW_DATA_DIR / "raw_shipment_tenders.csv")

    fact_flights, fact_shipments, kpis = optimize_portfolio_capacity(raw_flights, raw_shipments)
    run_qa_assertions(dim_route, dim_fleet, dim_product, fact_flights, fact_shipments, kpis)

    tables_to_export = {
        "dim_route_network": dim_route,
        "dim_aircraft_fleet": dim_fleet,
        "dim_cargo_product": dim_product,
        "fact_flight_capacity": fact_flights,
        "fact_shipment_bookings": fact_shipments,
    }

    for table_name, records in tables_to_export.items():
        target_file = PROCESSED_DATA_DIR / f"{table_name}.csv"
        write_table_to_csv(records, SCHEMA_COLUMNS[table_name], target_file)
        print(f"[EXPORTED] {target_file.name:<30} | Rows: {len(records):,}")

    print("-" * 76)
    print("LOCKED EXECUTIVE KPI TELEMETRY (90-DAY AUH PORTFOLIO)")
    print("-" * 76)
    for metric_name, metric_val in kpis.items():
        print(f"  {metric_name:<32}: {metric_val:,}")
    print("=" * 76)
    print("PIPELINE STATUS: 100% SUCCESS — ALL QA ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
