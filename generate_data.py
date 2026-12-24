"""
AeroCargo YieldPulse RM Suite — Synthetic AUH Flight and Shipment Generator
Author: Muhammad Asgher | Commercial Aviation and Revenue Intelligence
Purpose: Generates deterministic Dimension tables and raw Fact flight/shipment
         records across a 10-route, 20-daily-flight Abu Dhabi (AUH) hub
         portfolio over a 90-day operating window using native Python libraries.
"""

from datetime import date, timedelta
import math
import random

from src.config import (
    AIRCRAFT_FLEET_SPEC,
    CARGO_PRODUCT_SPEC,
    RANDOM_SEED,
    ROUTE_NETWORK_SPEC,
    SIMULATION_DAYS,
    START_DATE,
)


def build_dimension_tables() -> tuple[list[dict], list[dict], list[dict]]:
    """Constructs normalized Star Schema Dimension record lists."""
    dim_route = [
        {k: v for k, v in route.items() if k != "primary_fleet"}
        for route in ROUTE_NETWORK_SPEC
    ]
    dim_fleet = [dict(fleet) for fleet in AIRCRAFT_FLEET_SPEC]
    dim_product = [dict(prod) for prod in CARGO_PRODUCT_SPEC]
    return dim_route, dim_fleet, dim_product


def generate_raw_portfolio_data() -> tuple[list[dict], list[dict]]:
    """
    Simulates 1,800 flight legs (20 daily flights x 90 days) and ~48,500 AWB
    shipment bookings with deterministic demand curves, IRROPS swaps, and truck delays.
    """
    rng = random.Random(RANDOM_SEED)
    start_dt = date.fromisoformat(START_DATE)
    dates = [start_dt + timedelta(days=offset) for offset in range(SIMULATION_DAYS)]

    fleet_lookup = {item["aircraft_code"]: item for item in AIRCRAFT_FLEET_SPEC}
    product_codes = [p["product_code"] for p in CARGO_PRODUCT_SPEC]
    product_lookup = {p["product_code"]: p for p in CARGO_PRODUCT_SPEC}

    product_weights = [0.16, 0.14, 0.18, 0.10, 0.22, 0.20]
    channel_choices = ["Seasonal Allotment", "Spot Free-Sale", "Network Transfer"]
    channel_weights = [0.45, 0.35, 0.20]

    flight_records: list[dict] = []
    shipment_records: list[dict] = []

    flight_counter = 100
    awb_seq = 100001

    for flight_date in dates:
        day_of_week = flight_date.weekday()
        dow_factor = 1.07 if day_of_week in (2, 3, 4) else (0.94 if day_of_week == 6 else 1.00)

        for route in ROUTE_NETWORK_SPEC:
            route_id = route["route_id"]
            base_rate = route["base_rate_usd_kg"]
            primary_aircraft = route["primary_fleet"]
            truck_linked = route["truck_feeder_linked"]

            for freq_idx in range(1, route["daily_frequency"] + 1):
                flight_counter += 1
                flight_num = f"EY{900 + (flight_counter % 899)}"
                date_str = flight_date.strftime("%Y%m%d")
                flight_leg_id = f"{date_str}-{route_id}-{freq_idx}"

                irrops_downgrade = rng.random() < 0.032
                if irrops_downgrade and primary_aircraft == "B777F":
                    active_aircraft = "B777-300ER"
                elif irrops_downgrade and primary_aircraft == "A350-1000":
                    active_aircraft = "B787-9"
                else:
                    active_aircraft = primary_aircraft

                fleet_spec = fleet_lookup[active_aircraft]
                scheduled_payload = float(fleet_spec["max_payload_kg"])

                if fleet_spec["service_type"] == "Passenger Belly":
                    belly_variance = rng.uniform(0.95, 1.04)
                    scheduled_payload = round(scheduled_payload * belly_variance, 2)

                if truck_linked and rng.random() < 0.075:
                    truck_delay_mins = rng.randint(25, 134)
                else:
                    truck_delay_mins = rng.choice([0, 0, 0, 5, 10, 15])

                demand_ratio = rng.uniform(0.91, 1.05) * dow_factor
                target_demand_kg = scheduled_payload * demand_ratio

                accumulated_kg = 0.0
                leg_shipments: list[dict] = []

                while accumulated_kg < target_demand_kg:
                    prod_code = rng.choices(product_codes, weights=product_weights, k=1)[0]
                    prod_spec = product_lookup[prod_code]
                    channel = rng.choices(channel_choices, weights=channel_weights, k=1)[0]

                    if fleet_spec["service_type"] == "Freighter":
                        raw_wt = math.exp(rng.gauss(7.95, 0.55))
                        wt_kg = round(min(14500.0, max(350.0, raw_wt)), 2)
                    else:
                        raw_wt = math.exp(rng.gauss(6.55, 0.50))
                        wt_kg = round(min(3800.0, max(120.0, raw_wt)), 2)

                    if accumulated_kg + wt_kg > target_demand_kg * 1.04:
                        wt_kg = round(max(120.0, target_demand_kg - accumulated_kg), 2)

                    spot_premium = 1.06 if channel == "Spot Free-Sale" else (0.96 if channel == "Seasonal Allotment" else 1.00)
                    rate_noise = rng.uniform(0.97, 1.05)
                    rate_per_kg = round(base_rate * prod_spec["yield_multiplier"] * spot_premium * rate_noise, 2)
                    shipment_rev = round(wt_kg * rate_per_kg, 2)

                    tier_base_score = {1: 88.0, 2: 72.0, 3: 54.0, 4: 36.0}[prod_spec["obpl_priority_tier"]]
                    obpl_score = round(min(100.0, tier_base_score + (rate_per_kg * 1.85)), 2)

                    is_no_show = rng.random() < 0.058
                    init_status = "No-Show" if is_no_show else "Confirmed"

                    awb_id = f"607-{awb_seq:08d}"
                    awb_seq += 1

                    leg_shipments.append(
                        {
                            "awb_id": awb_id,
                            "flight_leg_id": flight_leg_id,
                            "product_code": prod_code,
                            "chargeable_weight_kg": wt_kg,
                            "rate_per_kg_usd": rate_per_kg,
                            "shipment_revenue_usd": shipment_rev,
                            "obpl_score": obpl_score,
                            "booking_status": init_status,
                            "allocation_channel": channel,
                        }
                    )
                    accumulated_kg += wt_kg
                    if len(leg_shipments) >= 42:
                        break

                booked_kg = round(sum(s["chargeable_weight_kg"] for s in leg_shipments), 2)

                flight_records.append(
                    {
                        "flight_leg_id": flight_leg_id,
                        "route_id": route_id,
                        "aircraft_code": active_aircraft,
                        "flight_number": flight_num,
                        "flight_date": flight_date.isoformat(),
                        "scheduled_payload_kg": scheduled_payload,
                        "booked_chargeable_kg": booked_kg,
                        "irrops_downgrade_flag": irrops_downgrade,
                        "truck_delay_mins": truck_delay_mins,
                    }
                )
                shipment_records.extend(leg_shipments)

    return flight_records, shipment_records
