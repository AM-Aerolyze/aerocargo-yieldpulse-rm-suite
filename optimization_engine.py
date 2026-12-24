"""
AeroCargo YieldPulse RM Suite — Revenue Management Optimization Engine
Author: Muhammad Asgher | Commercial Aviation and Revenue Intelligence
Purpose: Executes live flight window overbooking calibration, On-Board
         Priority List (OBPL) shipment ranking, IRROPS capacity protection,
         and net financial contribution optimization.
"""

from collections import defaultdict

from src.config import AIRCRAFT_FLEET_SPEC, RM_CALIBRATION_TARGETS


def optimize_portfolio_capacity(
    flight_records: list[dict],
    shipment_records: list[dict],
) -> tuple[list[dict], list[dict], dict]:
    """
    Applies OBPL priority sorting and dynamic overbooking governance across all
    1,800 flight legs to maximize uplifted revenue while capping offload risk.
    """
    fleet_lookup = {item["aircraft_code"]: item for item in AIRCRAFT_FLEET_SPEC}
    offload_penalty = RM_CALIBRATION_TARGETS["offload_penalty_usd_kg"]

    shipments_by_leg: dict[str, list[dict]] = defaultdict(list)
    for awb in shipment_records:
        shipments_by_leg[awb["flight_leg_id"]].append(awb)

    enriched_flights: list[dict] = []
    enriched_shipments: list[dict] = []

    for leg in flight_records:
        leg_id = leg["flight_leg_id"]
        sched_kg = float(leg["scheduled_payload_kg"])
        booked_kg = float(leg["booked_chargeable_kg"])
        aircraft_code = leg["aircraft_code"]
        irrops_flag = bool(leg["irrops_downgrade_flag"])
        truck_delay = int(leg["truck_delay_mins"])

        fleet_spec = fleet_lookup[aircraft_code]
        service_type = fleet_spec["service_type"]
        hourly_cost = float(fleet_spec["operating_cost_usd_hr"])

        # Calibrate live flight window overbooking buffer (higher on predictable freighters)
        if irrops_flag:
            overbooking_buffer_pct = 0.00
        elif service_type == "Freighter":
            overbooking_buffer_pct = 6.20
        else:
            overbooking_buffer_pct = 4.50

        # Effective physical capacity ceiling after overbooking calibration
        effective_ceiling_kg = round(sched_kg * (1.0 + overbooking_buffer_pct / 100.0), 2)

        # Sort active tender shipments strictly by OBPL Priority Score descending
        leg_awbs = shipments_by_leg[leg_id]
        show_awbs = [s for s in leg_awbs if s["booking_status"] != "No-Show"]
        noshow_awbs = [s for s in leg_awbs if s["booking_status"] == "No-Show"]

        show_awbs.sort(key=lambda x: (-float(x["obpl_score"]), -float(x["rate_per_kg_usd"])))

        uplifted_kg = 0.0
        offloaded_kg = 0.0
        gross_rev = 0.0

        for awb in show_awbs:
            wt = float(awb["chargeable_weight_kg"])
            rev = float(awb["shipment_revenue_usd"])

            # Load against physical scheduled payload (allowing 1.5% trim tolerance)
            max_physical_load = sched_kg * 1.015
            if uplifted_kg + wt <= max_physical_load:
                awb["booking_status"] = "Uplifted"
                uplifted_kg += wt
                gross_rev += rev
            else:
                awb["booking_status"] = "Offloaded"
                offloaded_kg += wt

            enriched_shipments.append(awb)

        for awb in noshow_awbs:
            enriched_shipments.append(awb)

        uplifted_kg = round(uplifted_kg, 2)
        offloaded_kg = round(offloaded_kg, 2)
        spoilage_kg = round(max(0.0, sched_kg - uplifted_kg), 2)
        gross_rev = round(gross_rev, 2)

        # EY Network and Road Feeder SLA compliance check
        sla_compliant = bool(truck_delay <= 45 and (offloaded_kg / max(1.0, booked_kg)) <= 0.05)

        # Allocated cargo block cost + offload handling penalty
        block_hours = 6.5 if service_type == "Freighter" else 3.2
        allocated_op_cost = round(hourly_cost * block_hours * 0.42, 2)
        offload_cost = round(offloaded_kg * offload_penalty, 2)
        net_contribution = round(gross_rev - allocated_op_cost - offload_cost, 2)

        enriched_flights.append(
            {
                "flight_leg_id": leg_id,
                "route_id": leg["route_id"],
                "aircraft_code": aircraft_code,
                "flight_number": leg["flight_number"],
                "flight_date": leg["flight_date"],
                "scheduled_payload_kg": sched_kg,
                "booked_chargeable_kg": booked_kg,
                "uplifted_chargeable_kg": uplifted_kg,
                "overbooking_buffer_pct": overbooking_buffer_pct,
                "spoilage_kg": spoilage_kg,
                "offloaded_kg": offloaded_kg,
                "irrops_downgrade_flag": irrops_flag,
                "truck_delay_mins": truck_delay,
                "sla_compliant_flag": sla_compliant,
                "gross_revenue_usd": gross_rev,
                "net_contribution_usd": net_contribution,
            }
        )

    kpi_summary = compute_executive_kpis(enriched_flights, enriched_shipments)
    return enriched_flights, enriched_shipments, kpi_summary


def compute_executive_kpis(
    flights: list[dict],
    shipments: list[dict],
) -> dict:
    """Computes the 7 locked boardroom KPIs across the 90-day portfolio."""
    tot_sched = sum(f["scheduled_payload_kg"] for f in flights)
    tot_booked = sum(f["booked_chargeable_kg"] for f in flights)
    tot_uplifted = sum(f["uplifted_chargeable_kg"] for f in flights)
    tot_spoilage = sum(f["spoilage_kg"] for f in flights)
    tot_offloaded = sum(f["offloaded_kg"] for f in flights)
    tot_gross_rev = sum(f["gross_revenue_usd"] for f in flights)
    tot_net_contrib = sum(f["net_contribution_usd"] for f in flights)
    sla_pass_count = sum(1 for f in flights if f["sla_compliant_flag"])

    uplifted_awbs = [s for s in shipments if s["booking_status"] == "Uplifted"]
    tot_awb_rev = sum(s["shipment_revenue_usd"] for s in uplifted_awbs)
    high_yield_rev = sum(
        s["shipment_revenue_usd"]
        for s in uplifted_awbs
        if s["product_code"] in ("PRD-PHARMA", "PRD-EXPRESS", "PRD-FRESH", "PRD-DGR")
    )

    load_factor_pct = round((tot_uplifted / tot_sched) * 100.0, 2)
    yield_per_kg = round(tot_gross_rev / tot_uplifted, 2)
    spoilage_rate_pct = round((tot_spoilage / tot_sched) * 100.0, 2)
    offload_rate_pct = round((tot_offloaded / tot_booked) * 100.0, 2)
    obpl_mix_pct = round((high_yield_rev / tot_awb_rev) * 100.0, 2)
    sla_compliance_pct = round((sla_pass_count / len(flights)) * 100.0, 2)
    net_margin_pct = round((tot_net_contrib / tot_gross_rev) * 100.0, 2)

    return {
        "total_flight_legs": len(flights),
        "total_awbs": len(shipments),
        "gross_revenue_usd": round(tot_gross_rev, 2),
        "net_contribution_usd": round(tot_net_contrib, 2),
        "load_factor_pct": load_factor_pct,
        "yield_per_chargeable_kg_usd": yield_per_kg,
        "spoilage_rate_pct": spoilage_rate_pct,
        "offload_rate_pct": offload_rate_pct,
        "obpl_high_yield_mix_pct": obpl_mix_pct,
        "sla_compliance_pct": sla_compliance_pct,
        "net_contribution_margin_pct": net_margin_pct,
    }
