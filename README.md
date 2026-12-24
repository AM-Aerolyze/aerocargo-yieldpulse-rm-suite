# AeroCargo YieldPulse RM Suite

**End-to-End Air Cargo Revenue Management, Belly-Hold and Freighter Capacity Steering, and OBPL Optimization Engine (Abu Dhabi AUH Hub)**

[![Live Executive Showcase](https://shields.io)](https://github.io)
[![Python 3.12](https://shields.io)](run_pipeline.py)
[![SQL Star Schema](https://shields.io)](sql/03_executive_kpi_views.sql)
[![Power BI Full HD](https://shields.io)](powerbi/AeroCargo_YieldPulse_RM_Suite.pbix)

---

## 1. Executive Summary (BLUF)

**AeroCargo YieldPulse RM Suite** is a full-stack commercial aviation Business Intelligence platform engineered to solve the core revenue management challenges of an international hub cargo carrier operating **10 global routes and 20 daily flights** out of **Abu Dhabi (AUH)** across mixed passenger belly-hold and main-deck freighter fleets.

* **Live Executive Portfolio Showcase:** [https://github.io](https://github.io)
* **C-Suite Decision Memo:** [docs/Executive_Insights_Brief.md](docs/Executive_Insights_Brief.md)

### Locked Headline Telemetry (90-Day Operating Window | 1,800 Flight Legs | 49,846 AWBs)

| Executive KPI | Locked Performance | Industry Benchmark / Target | Commercial Impact |
| :--- | :---: | :---: | :--- |
| **Gross Portfolio Revenue** | **USD 351.64M** | Baseline Static Allocation | **USD 351,638,058.26** verified across Python, SQL, and Power BI |
| **Net Portfolio Contribution** | **USD 314.40M** | **89.41%** Net Margin | **USD 314,396,670.40** after block operating and offload costs |
| **Cargo Load Factor** | **94.16%** | **81.50%** Industry Baseline | **+12.66 percentage points** capacity utilization uplift |
| **Yield per Chargeable Kg** | **USD 3.75 / kg** | Blended Network Tariff | Driven by dynamic spot premiums and OBPL tier governance |
| **Capacity Spoilage Rate** | **5.98%** | **7.80%** Industry Baseline | **-1.82 percentage points** reduction in unutilized capacity |
| **Controlled Offload Rate** | **1.41%** | **< 2.00%** Executive Ceiling | Strictly contained via live-window overbooking calibration |
| **OBPL High-Yield Mix** | **69.93%** | Tier 1 and Tier 2 Share | **USD 245.88M** from Pharma, Express, Perishables, and DGR |
| **Network and Truck SLA** | **83.83%** | **7.58 min** Avg Truck Delay | Flags European and North American road feeder bottlenecks |

---

## 2. End-to-End Architecture

```text
aerocargo-yieldpulse-rm-suite/
├── data/
│   ├── raw/                             # Raw simulated AUH schedules and shipment tenders
│   └── processed/                       # Validated Star Schema CSVs and SQLite database
├── sql/
│   ├── 01_ddl_star_schema.sql           # 5-table relational Star Schema DDL and indexes
│   ├── 02_data_ingestion.sql            # Referential integrity and zero-orphan audit queries
│   └── 03_executive_kpi_views.sql       # Boardroom CTE views and window contribution rankings
├── powerbi/
│   └── AeroCargo_YieldPulse_RM_Suite.pbix  # 3-page Full HD (1920x1080) C-Suite Power BI suite
├── docs/
│   ├── images/                          # Full HD dashboard screenshots (Pages 1, 2, and 3)
│   └── Executive_Insights_Brief.md      # Boardroom BLUF decision memorandum
├── __init__.py                          # Package initialization
├── config.py                            # Deterministic seed (2030), 10-route specs, fleet capacities
├── generate_data.py                     # Native-Python flight, AWB, IRROPS, and truck generator
├── optimization_engine.py               # Live overbooking calibration and OBPL ranking engine
├── run_pipeline.py                      # Master ETL orchestrator and automated QA assertions
├── index.html                           # GitHub Pages interactive C-Suite showcase
├── requirements.txt                     # Environment specification
└── README.md                            # Repository documentation
```

---

## 3. Relational Star Schema Data Model

* **`dim_route_network` (`10 Routes`):** `route_id` (PK), `origin_iata`, `dest_iata`, `region`, `distance_km`, `daily_frequency`, `base_rate_usd_kg`, `truck_feeder_linked`
* **`dim_aircraft_fleet` (`5 Fleet Types`):** `aircraft_code` (PK), `aircraft_model`, `service_type` (Freighter vs. Passenger Belly), `max_payload_kg`, `max_volume_cbm`, `operating_cost_usd_hr`
* **`dim_cargo_product` (`6 OBPL Tiers`):** `product_code` (PK), `product_name`, `obpl_priority_tier` (1 to 4), `yield_multiplier`, `temp_controlled`, `dgr_regulated`
* **`fact_flight_capacity` (`1,800 Legs`):** `flight_leg_id` (PK), `route_id` (FK), `aircraft_code` (FK), `flight_number`, `flight_date`, `scheduled_payload_kg`, `booked_chargeable_kg`, `uplifted_chargeable_kg`, `overbooking_buffer_pct`, `spoilage_kg`, `offloaded_kg`, `irrops_downgrade_flag`, `truck_delay_mins`, `sla_compliant_flag`, `gross_revenue_usd`, `net_contribution_usd`
* **`fact_shipment_bookings` (`49,846 AWBs`):** `awb_id` (PK), `flight_leg_id` (FK), `product_code` (FK), `chargeable_weight_kg`, `rate_per_kg_usd`, `shipment_revenue_usd`, `obpl_score`, `booking_status`, `allocation_channel`

---

## 4. Core DAX Business Logic (`_Executive_Measures`)

```dax
Cargo Load Factor % =
DIVIDE(
    SUM(fact_flight_capacity[uplifted_chargeable_kg]),
    SUM(fact_flight_capacity[scheduled_payload_kg]),
    0
)

OBPL High-Yield Mix % =
VAR UpliftedRev =
    CALCULATE(
        SUM(fact_shipment_bookings[shipment_revenue_usd]),
        fact_shipment_bookings[booking_status] = "Uplifted"
    )
VAR HighYieldRev =
    CALCULATE(
        SUM(fact_shipment_bookings[shipment_revenue_usd]),
        fact_shipment_bookings[booking_status] = "Uplifted",
        dim_cargo_product[obpl_priority_tier] IN {1, 2}
    )
RETURN
DIVIDE(HighYieldRev, UpliftedRev, 0)
```

---

## 5. Executive Power BI Dashboard Suite (1920 x 1080 Full HD)

### Page 1: Executive Portfolio Steering (AUH Hub)
![Executive Portfolio Steering](docs/images/01_portfolio_steering.png)

### Page 2: Live Flight Overbooking and OBPL Engine
![Live Flight Overbooking and OBPL Engine](docs/images/02_overbooking_obpl.png)

### Page 3: Network IRROPS, Truck Feeders and SLA Monitor
![Network IRROPS and SLA Monitor](docs/images/03_irrops_sla_monitor.png)

---

## 6. Local Reproduction Steps

```bash
git clone https://github.com
cd aerocargo-yieldpulse-rm-suite
python run_pipeline.py
```

---

## 7. Data Governance and Legal Disclaimer

All flight schedules, capacity metrics, tariff rates, shipment records, and financial figures modeled within the **AeroCargo YieldPulse RM Suite** are synthetically engineered using deterministic mathematical simulations (`RANDOM_SEED = 2030`) for executive portfolio demonstration and analytical methodology validation. This repository contains zero proprietary, confidential, or non-public operational data belonging to Etihad Airways, Etihad Cargo, or any third-party aviation entity.
