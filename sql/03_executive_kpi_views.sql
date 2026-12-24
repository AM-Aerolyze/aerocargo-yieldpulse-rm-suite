-- =============================================================================
-- AeroCargo YieldPulse RM Suite — Executive KPI Views and Boardroom Telemetry
-- Author: Muhammad Asgher | Commercial Aviation and Revenue Intelligence
-- Purpose: Computes locked boardroom KPIs, route contribution rankings, and
--          freighter versus passenger belly-hold yield differentials.
-- =============================================================================

DROP VIEW IF EXISTS vw_executive_portfolio_kpis;
CREATE VIEW vw_executive_portfolio_kpis AS
WITH flight_agg AS (
    SELECT
        COUNT(flight_leg_id) AS total_flight_legs,
        ROUND(SUM(scheduled_payload_kg), 2) AS total_scheduled_kg,
        ROUND(SUM(booked_chargeable_kg), 2) AS total_booked_kg,
        ROUND(SUM(uplifted_chargeable_kg), 2) AS total_uplifted_kg,
        ROUND(SUM(spoilage_kg), 2) AS total_spoilage_kg,
        ROUND(SUM(offloaded_kg), 2) AS total_offloaded_kg,
        ROUND(SUM(gross_revenue_usd), 2) AS gross_revenue_usd,
        ROUND(SUM(net_contribution_usd), 2) AS net_contribution_usd,
        SUM(CASE WHEN sla_compliant_flag = 'True' THEN 1 ELSE 0 END) AS sla_pass_legs
    FROM fact_flight_capacity
),
awb_agg AS (
    SELECT
        COUNT(awb_id) AS total_awbs,
        ROUND(SUM(CASE WHEN s.booking_status = 'Uplifted' THEN s.shipment_revenue_usd ELSE 0 END), 2) AS uplifted_awb_rev,
        ROUND(SUM(CASE WHEN s.booking_status = 'Uplifted' AND p.obpl_priority_tier IN (1, 2)
                       THEN s.shipment_revenue_usd ELSE 0 END), 2) AS obpl_high_yield_rev
    FROM fact_shipment_bookings s
    JOIN dim_cargo_product p ON s.product_code = p.product_code
)
SELECT
    f.total_flight_legs,
    a.total_awbs,
    f.gross_revenue_usd,
    f.net_contribution_usd,
    ROUND((f.total_uplifted_kg / f.total_scheduled_kg) * 100.0, 2) AS load_factor_pct,
    ROUND(f.gross_revenue_usd / f.total_uplifted_kg, 2) AS yield_per_chargeable_kg_usd,
    ROUND((f.total_spoilage_kg / f.total_scheduled_kg) * 100.0, 2) AS spoilage_rate_pct,
    ROUND((f.total_offloaded_kg / f.total_booked_kg) * 100.0, 2) AS offload_rate_pct,
    ROUND((a.obpl_high_yield_rev / a.uplifted_awb_rev) * 100.0, 2) AS obpl_high_yield_mix_pct,
    ROUND((CAST(f.sla_pass_legs AS FLOAT) / f.total_flight_legs) * 100.0, 2) AS sla_compliance_pct,
    ROUND((f.net_contribution_usd / f.gross_revenue_usd) * 100.0, 2) AS net_contribution_margin_pct
FROM flight_agg f
CROSS JOIN awb_agg a;

-- -----------------------------------------------------------------------------
-- VIEW 2: ROUTE PORTFOLIO STEERING SCORECARD (10 ROUTES RANKED BY CONTRIBUTION)
-- -----------------------------------------------------------------------------
DROP VIEW IF EXISTS vw_route_steering_scorecard;
CREATE VIEW vw_route_steering_scorecard AS
SELECT
    r.route_id,
    r.dest_iata,
    r.region,
    r.daily_frequency,
    COUNT(f.flight_leg_id) AS legs_operated,
    ROUND((SUM(f.uplifted_chargeable_kg) / SUM(f.scheduled_payload_kg)) * 100.0, 2) AS route_load_factor_pct,
    ROUND(SUM(f.gross_revenue_usd) / SUM(f.uplifted_chargeable_kg), 2) AS route_yield_usd_kg,
    ROUND((SUM(f.spoilage_kg) / SUM(f.scheduled_payload_kg)) * 100.0, 2) AS route_spoilage_pct,
    ROUND(SUM(f.gross_revenue_usd), 2) AS route_gross_revenue_usd,
    ROUND(SUM(f.net_contribution_usd), 2) AS route_net_contribution_usd,
    RANK() OVER (ORDER BY SUM(f.net_contribution_usd) DESC) AS contribution_rank
FROM fact_flight_capacity f
JOIN dim_route_network r ON f.route_id = r.route_id
GROUP BY r.route_id, r.dest_iata, r.region, r.daily_frequency;
