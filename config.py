"""
AeroCargo YieldPulse RM Suite — Enterprise Configuration Module
Author: Muhammad Asgher | Commercial Aviation and Revenue Intelligence
Purpose: Defines deterministic simulation seeds, Abu Dhabi (AUH) hub route
         network parameters, fleet capacities, OBPL product tiers, and strict
         Star Schema data contracts.
"""

from pathlib import Path

# ==============================================================================
# 1. DETERMINISTIC SIMULATION AND DIRECTORY CONFIGURATION
# ==============================================================================
RANDOM_SEED: int = 2030  # Aligned with Etihad Journey 2030 strategic horizon
SIMULATION_DAYS: int = 90
START_DATE: str = "2026-07-01"  # Q3 2026 90-Day Operating Window

BASE_DIR: Path = Path(__file__).resolve().parent.parent
RAW_DATA_DIR: Path = BASE_DIR / "data" / "raw"
PROCESSED_DATA_DIR: Path = BASE_DIR / "data" / "processed"

# ==============================================================================
# 2. DIMENSION 1: AUH HUB ROUTE NETWORK (10 ROUTES / 20 DAILY FLIGHTS)
# ==============================================================================
ROUTE_NETWORK_SPEC: list[dict] = [
    {
        "route_id": "RT-AUH-LHR",
        "origin_iata": "AUH",
        "dest_iata": "LHR",
        "region": "Europe",
        "distance_km": 5515,
        "daily_frequency": 3,
        "base_rate_usd_kg": 3.15,
        "truck_feeder_linked": True,
        "primary_fleet": "B787-9",
    },
    {
        "route_id": "RT-AUH-FRA",
        "origin_iata": "AUH",
        "dest_iata": "FRA",
        "region": "Europe",
        "distance_km": 4845,
        "daily_frequency": 2,
        "base_rate_usd_kg": 2.95,
        "truck_feeder_linked": True,
        "primary_fleet": "B777F",
    },
    {
        "route_id": "RT-AUH-AMS",
        "origin_iata": "AUH",
        "dest_iata": "AMS",
        "region": "Europe",
        "distance_km": 5170,
        "daily_frequency": 2,
        "base_rate_usd_kg": 3.05,
        "truck_feeder_linked": True,
        "primary_fleet": "B777F",
    },
    {
        "route_id": "RT-AUH-JFK",
        "origin_iata": "AUH",
        "dest_iata": "JFK",
        "region": "North America",
        "distance_km": 11020,
        "daily_frequency": 2,
        "base_rate_usd_kg": 4.25,
        "truck_feeder_linked": True,
        "primary_fleet": "A350-1000",
    },
    {
        "route_id": "RT-AUH-ORD",
        "origin_iata": "AUH",
        "dest_iata": "ORD",
        "region": "North America",
        "distance_km": 11680,
        "daily_frequency": 1,
        "base_rate_usd_kg": 4.10,
        "truck_feeder_linked": True,
        "primary_fleet": "B777F",
    },
    {
        "route_id": "RT-AUH-PVG",
        "origin_iata": "AUH",
        "dest_iata": "PVG",
        "region": "Asia Pacific",
        "distance_km": 6465,
        "daily_frequency": 2,
        "base_rate_usd_kg": 2.90,
        "truck_feeder_linked": False,
        "primary_fleet": "B777F",
    },
    {
        "route_id": "RT-AUH-HKG",
        "origin_iata": "AUH",
        "dest_iata": "HKG",
        "region": "Asia Pacific",
        "distance_km": 5990,
        "daily_frequency": 2,
        "base_rate_usd_kg": 2.85,
        "truck_feeder_linked": False,
        "primary_fleet": "B777F",
    },
    {
        "route_id": "RT-AUH-SIN",
        "origin_iata": "AUH",
        "dest_iata": "SIN",
        "region": "Asia Pacific",
        "distance_km": 5890,
        "daily_frequency": 2,
        "base_rate_usd_kg": 2.75,
        "truck_feeder_linked": False,
        "primary_fleet": "B787-10",
    },
    {
        "route_id": "RT-AUH-BOM",
        "origin_iata": "AUH",
        "dest_iata": "BOM",
        "region": "Indian Subcontinent",
        "distance_km": 1975,
        "daily_frequency": 2,
        "base_rate_usd_kg": 1.95,
        "truck_feeder_linked": False,
        "primary_fleet": "B777-300ER",
    },
    {
        "route_id": "RT-AUH-NBO",
        "origin_iata": "AUH",
        "dest_iata": "NBO",
        "region": "Middle East and Africa",
        "distance_km": 3590,
        "daily_frequency": 2,
        "base_rate_usd_kg": 2.45,
        "truck_feeder_linked": False,
        "primary_fleet": "B787-9",
    },
]

# ==============================================================================
# 3. DIMENSION 2: AIRCRAFT FLEET SPECIFICATIONS (FREIGHTER AND PASSENGER BELLY)
# ==============================================================================
AIRCRAFT_FLEET_SPEC: list[dict] = [
    {
        "aircraft_code": "B777F",
        "aircraft_model": "Boeing 777-200LRF Freighter",
        "service_type": "Freighter",
        "max_payload_kg": 102000.00,
        "max_volume_cbm": 653.00,
        "operating_cost_usd_hr": 14800.00,
    },
    {
        "aircraft_code": "B777-300ER",
        "aircraft_model": "Boeing 777-300ER Belly",
        "service_type": "Passenger Belly",
        "max_payload_kg": 22500.00,
        "max_volume_cbm": 135.00,
        "operating_cost_usd_hr": 3600.00,
    },
    {
        "aircraft_code": "B787-9",
        "aircraft_model": "Boeing 787-9 Dreamliner Belly",
        "service_type": "Passenger Belly",
        "max_payload_kg": 16500.00,
        "max_volume_cbm": 102.00,
        "operating_cost_usd_hr": 2750.00,
    },
    {
        "aircraft_code": "B787-10",
        "aircraft_model": "Boeing 787-10 Dreamliner Belly",
        "service_type": "Passenger Belly",
        "max_payload_kg": 19500.00,
        "max_volume_cbm": 120.00,
        "operating_cost_usd_hr": 3100.00,
    },
    {
        "aircraft_code": "A350-1000",
        "aircraft_model": "Airbus A350-1000 Belly",
        "service_type": "Passenger Belly",
        "max_payload_kg": 21000.00,
        "max_volume_cbm": 128.00,
        "operating_cost_usd_hr": 3350.00,
    },
]

# ==============================================================================
# 4. DIMENSION 3: CARGO PRODUCT AND OBPL PRIORITY TIERS
# ==============================================================================
CARGO_PRODUCT_SPEC: list[dict] = [
    {
        "product_code": "PRD-PHARMA",
        "product_name": "PharmaLife Temp-Controlled",
        "obpl_priority_tier": 1,
        "yield_multiplier": 1.68,
        "temp_controlled": True,
        "dgr_regulated": False,
    },
    {
        "product_code": "PRD-EXPRESS",
        "product_name": "FlightValet Critical Express",
        "obpl_priority_tier": 1,
        "yield_multiplier": 1.55,
        "temp_controlled": False,
        "dgr_regulated": False,
    },
    {
        "product_code": "PRD-FRESH",
        "product_name": "FreshForward Perishables",
        "obpl_priority_tier": 2,
        "yield_multiplier": 1.24,
        "temp_controlled": True,
        "dgr_regulated": False,
    },
    {
        "product_code": "PRD-DGR",
        "product_name": "SafeGuard Dangerous Goods",
        "obpl_priority_tier": 2,
        "yield_multiplier": 1.32,
        "temp_controlled": False,
        "dgr_regulated": True,
    },
    {
        "product_code": "PRD-ECOM",
        "product_name": "SkyCommerce E-Commerce",
        "obpl_priority_tier": 3,
        "yield_multiplier": 0.98,
        "temp_controlled": False,
        "dgr_regulated": False,
    },
    {
        "product_code": "PRD-GEN",
        "product_name": "General Dry Cargo",
        "obpl_priority_tier": 4,
        "yield_multiplier": 0.78,
        "temp_controlled": False,
        "dgr_regulated": False,
    },
]

# ==============================================================================
# 5. REVENUE MANAGEMENT CALIBRATION PARAMETERS AND SCHEMA CONTRACT
# ==============================================================================
RM_CALIBRATION_TARGETS: dict = {
    "expected_routes": 10,
    "expected_daily_flights": 20,
    "expected_total_legs": 1800,
    "baseline_load_factor_pct": 81.50,
    "baseline_spoilage_rate_pct": 7.80,
    "max_offload_ceiling_pct": 2.00,
    "offload_penalty_usd_kg": 0.85,
    "spoilage_opportunity_cost_factor": 0.65,
}

SCHEMA_COLUMNS: dict[str, list[str]] = {
    "dim_route_network": [
        "route_id",
        "origin_iata",
        "dest_iata",
        "region",
        "distance_km",
        "daily_frequency",
        "base_rate_usd_kg",
        "truck_feeder_linked",
    ],
    "dim_aircraft_fleet": [
        "aircraft_code",
        "aircraft_model",
        "service_type",
        "max_payload_kg",
        "max_volume_cbm",
        "operating_cost_usd_hr",
    ],
    "dim_cargo_product": [
        "product_code",
        "product_name",
        "obpl_priority_tier",
        "yield_multiplier",
        "temp_controlled",
        "dgr_regulated",
    ],
    "fact_flight_capacity": [
        "flight_leg_id",
        "route_id",
        "aircraft_code",
        "flight_number",
        "flight_date",
        "scheduled_payload_kg",
        "booked_chargeable_kg",
        "uplifted_chargeable_kg",
        "overbooking_buffer_pct",
        "spoilage_kg",
        "offloaded_kg",
        "irrops_downgrade_flag",
        "truck_delay_mins",
        "sla_compliant_flag",
        "gross_revenue_usd",
        "net_contribution_usd",
    ],
    "fact_shipment_bookings": [
        "awb_id",
        "flight_leg_id",
        "product_code",
        "chargeable_weight_kg",
        "rate_per_kg_usd",
        "shipment_revenue_usd",
        "obpl_score",
        "booking_status",
        "allocation_channel",
    ],
}
