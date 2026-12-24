# EXECUTIVE INSIGHTS BRIEFING: AEROCARGO YIELDPULSE RM SUITE

**Prepared By:** Muhammad Asgher | Commercial Aviation and Revenue Intelligence (Abu Dhabi, UAE)  
**Target Domain:** Air Cargo Revenue Management, Belly-Hold and Freighter Capacity Steering, OBPL Optimization  
**Portfolio Scope:** 10 International Routes | 20 Daily Flights | 1,800 Flight Legs | 49,846 Air Waybills (Q3 2026 Simulation)  
**Repository:** [github.com/AM-Aerolyze/aerocargo-yieldpulse-rm-suite](https://github.com/AM-Aerolyze/aerocargo-yieldpulse-rm-suite)  
**Live Showcase:** [am-aerolyze.github.io/aerocargo-yieldpulse-rm-suite](https://github.io)

---

## 1. BOTTOM LINE UP FRONT (BLUF)

* **Commercial Headline:** Deploying deterministic overbooking buffers (**6.20%** on dedicated B777F freighters and **4.50%** on passenger belly-hold widebodies) paired with strict On-Board Priority List (OBPL) ranking generated **USD 351.64 Million** in gross cargo revenue and **USD 314.40 Million** in net contribution (**89.41%** net margin) across 1,800 simulated Abu Dhabi (AUH) hub flight legs.
* **Capacity Utilization Gain:** Portfolio cargo load factor reached **94.16%** (**+12.66 percentage points** above the **81.50%** industry baseline), compressing live-window capacity spoilage from **7.80%** down to **5.98%** while maintaining a strictly controlled offload rate of **1.41%** (well below the **2.00%** executive risk ceiling).
* **High-Yield Mix Outperformance:** Prioritizing Tier 1 and Tier 2 commodities (PharmaLife temperature-controlled, FlightValet express, FreshForward perishables, and SafeGuard dangerous goods) captured **69.93%** of uplifted revenue at an average portfolio yield of **USD 3.75 per chargeable kilogram**.

---

## 2. ARCHITECTURAL FOUNDATION

To eliminate spreadsheet fragmentation between Revenue Management, Pricing, Operations Control, and Road Feeder trucking teams, **AeroCargo YieldPulse RM Suite** enforces a single source of truth across three integrated tiers:

1. **Deterministic Python Optimization Engine (`src/`):** Simulates 90 days of AUH hub flight operations across five aircraft types (`B777F`, `B777-300ER`, `B787-9`, `B787-10`, `A350-1000`), models passenger baggage payload variance, ranks tendered AWBs by composite OBPL score, and enforces automated referential integrity assertions.
2. **Relational SQL Star Schema (`sql/`):** Normalizes 49,846 AWBs and 1,800 flight legs into three Dimension tables (`dim_route_network`, `dim_aircraft_fleet`, `dim_cargo_product`) and two Fact tables (`fact_flight_capacity`, `fact_shipment_bookings`) with indexed executive KPI views.
3. **C-Suite Power BI Steering Suite (`powerbi/`):** Delivers three boardroom dashboards—*Portfolio Steering*, *Overbooking and OBPL Engine*, and *IRROPS and SLA Monitor*—reconciled to 100.00% decimal parity with Python and SQL.

---

## 3. KEY ANALYTICAL FINDINGS

### A. Fleet Service Economics (Main-Deck Freighter vs. Passenger Belly-Hold)
* **Dedicated Freighters (`B777F`):** Generated **USD 288.24 Million** (**81.97%** of total gross revenue) across high-volume trunk corridors (`AMS`, `FRA`, `PVG`, `HKG`, `ORD`), anchored by predictable 102-tonne main-deck payload envelopes that support a **6.20%** live-window overbooking buffer.
* **Passenger Belly-Hold (`B787-9`, `B787-10`, `B777-300ER`, `A350-1000`):** Generated **USD 63.40 Million** (**18.03%** of gross revenue) across high-frequency passenger gateways (`LHR`, `JFK`, `SIN`, `BOM`, `NBO`), where passenger baggage variability requires tighter **4.50%** overbooking thresholds to prevent costly tarmac offloads.

### B. Gateway Contribution Hierarchy (Top Performing Corridors)
* **European Truck-Linked Hubs Lead Net Contribution:** Amsterdam (`RT-AUH-AMS`, **USD 57.30M** net contribution) and Frankfurt (`RT-AUH-FRA`, **USD 54.07M**) ranked first and second overall, driven by dense pharmaceutical and perishable onward distribution via European Road Feeder Services.
* **Asia-Pacific Trunk Stability:** Shanghai (`RT-AUH-PVG`, **USD 52.58M**) and Hong Kong (`RT-AUH-HKG`, **USD 52.43M**) sustained load factors above **94.80%** with minimal spoilage.

### C. OBPL Product Tier and Channel Performance
* **Tier 1 and Tier 2 Yield Dominance:** `PharmaLife Temp-Controlled` (**USD 77.44M**), `FreshForward Perishables` (**USD 67.05M**), `FlightValet Critical Express` (**USD 63.86M**), and `SafeGuard Dangerous Goods` (**USD 37.53M**) collectively delivered **USD 245.88 Million** (**69.93%** of uplifted revenue), out-yielding `General Dry Cargo` (**USD 42.08M**) by over **1.9x** per chargeable kilogram.
* **Channel Balance:** `Seasonal Allotment` accounted for **22,453 AWBs** (**45.04%**), `Spot Free-Sale` captured **17,452 AWBs** (**35.01%**) at a **+6.00%** dynamic spot rate premium, and `Network Transfer` contributed **9,941 AWBs** (**19.94%**).

### D. IRROPS Aircraft Swaps and Road Feeder SLA Diagnostics
* **IRROPS Containment:** Across 1,800 flight legs, simulated aircraft downgrades (such as `B777F` to `B777-300ER` or `A350-1000` to `B787-9`) impacted roughly **3.2%** of departures (`USD 3.02M` net contribution vs. `USD 311.38M` on normal schedules). Zeroing out overbooking buffers immediately upon IRROPS trigger preserved Tier 1 OBPL uplift and kept portfolio offload rates at **1.41%**.
* **Truck Feeder Bottleneck:** Overall EY Network and Road Feeder SLA compliance reached **83.83%** with a portfolio mean truck delay of **7.58 minutes**; however, European and North American truck-linked gateways experienced concentrated delay spikes (up to **134 minutes**), representing the single largest operational lever for margin protection.

---

## 4. QUANTIFIED BOARDROOM RECOMMENDATIONS (90-DAY ACTION PLAN)

1. **Dynamic Route-Specific Overbooking Calibration (Days 1 to 30):** Replace static regional buffers with route-and-day-of-week elasticity thresholds—raising mid-week freighter buffers on `AMS`, `FRA`, and `PVG` from **6.20%** to **6.80%** to recover an estimated **USD 3.10M to USD 4.20M** in remaining belly and main-deck spoilage (`5.98%`).
2. **Automated OBPL Entry Conditions for Peak Windows (Days 31 to 60):** Enforce automated RM system entry conditions restricting Tier 4 `General Dry Cargo` acceptance inside T-48 hours on routes exceeding **90%** booked load factor, lifting OBPL high-yield mix from **69.93%** toward **74.00%**.
3. **Proactive Road Feeder Buffer Integration (Days 61 to 90):** Integrate live European and US truck feeder GPS telemetry into the T-24 flight window alert queue to trigger automated rebooking onto parallel daily frequencies (`LHR` 3x daily, `FRA`/`AMS`/`JFK` 2x daily), raising SLA compliance from **83.83%** above **93.00%**.

---

## 5. DATA GOVERNANCE AND LEGAL DISCLAIMER

All flight schedules, capacity metrics, tariff rates, shipment records, and financial figures modeled within the **AeroCargo YieldPulse RM Suite** are synthetically engineered using deterministic mathematical simulations (`RANDOM_SEED = 2030`) for executive portfolio demonstration and analytical methodology validation. This repository contains zero proprietary, confidential, or non-public operational data belonging to Etihad Airways, Etihad Cargo, or any third-party aviation entity.
