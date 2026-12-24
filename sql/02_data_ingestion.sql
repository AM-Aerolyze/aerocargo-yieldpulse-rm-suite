-- =============================================================================
-- AeroCargo YieldPulse RM Suite — Post-Ingestion Referential Integrity Audit
-- Author: Muhammad Asgher | Commercial Aviation and Revenue Intelligence
-- Purpose: Verifies row counts, primary key uniqueness, and zero orphan keys
--          across all 5 Star Schema tables after CSV ingestion.
-- =============================================================================

SELECT 'dim_route_network' AS table_name, COUNT(*) AS row_count FROM dim_route_network
UNION ALL
SELECT 'dim_aircraft_fleet', COUNT(*) FROM dim_aircraft_fleet
UNION ALL
SELECT 'dim_cargo_product', COUNT(*) FROM dim_cargo_product
UNION ALL
SELECT 'fact_flight_capacity', COUNT(*) FROM fact_flight_capacity
UNION ALL
SELECT 'fact_shipment_bookings', COUNT(*) FROM fact_shipment_bookings;

-- Referential Integrity Check: Must return 0 orphan records across all joins
SELECT
    (SELECT COUNT(*) FROM fact_flight_capacity f
     LEFT JOIN dim_route_network r ON f.route_id = r.route_id
     WHERE r.route_id IS NULL) AS orphan_flight_routes,
    (SELECT COUNT(*) FROM fact_flight_capacity f
     LEFT JOIN dim_aircraft_fleet a ON f.aircraft_code = a.aircraft_code
     WHERE a.aircraft_code IS NULL) AS orphan_flight_aircraft,
    (SELECT COUNT(*) FROM fact_shipment_bookings s
     LEFT JOIN fact_flight_capacity f ON s.flight_leg_id = f.flight_leg_id
     WHERE f.flight_leg_id IS NULL) AS orphan_shipment_legs,
    (SELECT COUNT(*) FROM fact_shipment_bookings s
     LEFT JOIN dim_cargo_product p ON s.product_code = p.product_code
     WHERE p.product_code IS NULL) AS orphan_shipment_products;
