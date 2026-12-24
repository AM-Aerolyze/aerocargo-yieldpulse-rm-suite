-- =============================================================================
-- AeroCargo YieldPulse RM Suite — Relational Star Schema DDL
-- Author: Muhammad Asgher | Commercial Aviation and Revenue Intelligence
-- Dialect: ANSI SQL / SQLite Enterprise Compatible
-- =============================================================================

PRAGMA foreign_keys = OFF;

DROP TABLE IF EXISTS fact_shipment_bookings;
DROP TABLE IF EXISTS fact_flight_capacity;
DROP TABLE IF EXISTS dim_cargo_product;
DROP TABLE IF EXISTS dim_aircraft_fleet;
DROP TABLE IF EXISTS dim_route_network;

PRAGMA foreign_keys = ON;

-- -----------------------------------------------------------------------------
-- DIMENSION 1: AUH HUB ROUTE NETWORK (10 ROUTES / 20 DAILY FLIGHTS)
-- -----------------------------------------------------------------------------
CREATE TABLE dim_route_network (
    route_id            VARCHAR(10) PRIMARY KEY,
    origin_iata         VARCHAR(3)  NOT NULL,
    dest_iata           VARCHAR(3)  NOT NULL,
    region              VARCHAR(30) NOT NULL,
    distance_km         INTEGER     NOT NULL CHECK (distance_km > 0),
    daily_frequency     INTEGER     NOT NULL CHECK (daily_frequency > 0),
    base_rate_usd_kg    DECIMAL(8,2) NOT NULL CHECK (base_rate_usd_kg > 0),
    truck_feeder_linked VARCHAR(5)  NOT NULL
);

-- -----------------------------------------------------------------------------
-- DIMENSION 2: AIRCRAFT FLEET SPECIFICATIONS (FREIGHTER AND PASSENGER BELLY)
-- -----------------------------------------------------------------------------
CREATE TABLE dim_aircraft_fleet (
    aircraft_code         VARCHAR(15) PRIMARY KEY,
    aircraft_model        VARCHAR(40) NOT NULL,
    service_type          VARCHAR(20) NOT NULL,
    max_payload_kg        DECIMAL(10,2) NOT NULL CHECK (max_payload_kg > 0),
    max_volume_cbm        DECIMAL(8,2)  NOT NULL CHECK (max_volume_cbm > 0),
    operating_cost_usd_hr DECIMAL(10,2) NOT NULL CHECK (operating_cost_usd_hr > 0)
);

-- -----------------------------------------------------------------------------
-- DIMENSION 3: CARGO PRODUCT AND OBPL PRIORITY TIERS
-- -----------------------------------------------------------------------------
CREATE TABLE dim_cargo_product (
    product_code       VARCHAR(15) PRIMARY KEY,
    product_name       VARCHAR(40) NOT NULL,
    obpl_priority_tier INTEGER     NOT NULL CHECK (obpl_priority_tier BETWEEN 1 AND 4),
    yield_multiplier   DECIMAL(5,2) NOT NULL CHECK (yield_multiplier > 0),
    temp_controlled    VARCHAR(5)  NOT NULL,
    dgr_regulated      VARCHAR(5)  NOT NULL
);

-- -----------------------------------------------------------------------------
-- FACT 1: FLIGHT LEG CAPACITY, OVERBOOKING, AND CONTRIBUTION STEERING
-- -----------------------------------------------------------------------------
CREATE TABLE fact_flight_capacity (
    flight_leg_id          VARCHAR(25) PRIMARY KEY,
    route_id               VARCHAR(10) NOT NULL,
    aircraft_code          VARCHAR(15) NOT NULL,
    flight_number          VARCHAR(10) NOT NULL,
    flight_date            DATE        NOT NULL,
    scheduled_payload_kg   DECIMAL(10,2) NOT NULL,
    booked_chargeable_kg   DECIMAL(10,2) NOT NULL,
    uplifted_chargeable_kg DECIMAL(10,2) NOT NULL,
    overbooking_buffer_pct DECIMAL(5,2)  NOT NULL,
    spoilage_kg            DECIMAL(10,2) NOT NULL,
    offloaded_kg           DECIMAL(10,2) NOT NULL,
    irrops_downgrade_flag  VARCHAR(5)  NOT NULL,
    truck_delay_mins       INTEGER     NOT NULL,
    sla_compliant_flag     VARCHAR(5)  NOT NULL,
    gross_revenue_usd      DECIMAL(12,2) NOT NULL,
    net_contribution_usd   DECIMAL(12,2) NOT NULL,
    FOREIGN KEY (route_id) REFERENCES dim_route_network(route_id),
    FOREIGN KEY (aircraft_code) REFERENCES dim_aircraft_fleet(aircraft_code)
);

CREATE INDEX idx_fact_flight_route ON fact_flight_capacity(route_id);
CREATE INDEX idx_fact_flight_date  ON fact_flight_capacity(flight_date);

-- -----------------------------------------------------------------------------
-- FACT 2: AIR WAYBILL (AWB) SHIPMENT BOOKINGS AND OBPL PRIORITIZATION
-- -----------------------------------------------------------------------------
CREATE TABLE fact_shipment_bookings (
    awb_id               VARCHAR(15) PRIMARY KEY,
    flight_leg_id        VARCHAR(25) NOT NULL,
    product_code         VARCHAR(15) NOT NULL,
    chargeable_weight_kg DECIMAL(10,2) NOT NULL,
    rate_per_kg_usd      DECIMAL(8,2)  NOT NULL,
    shipment_revenue_usd DECIMAL(12,2) NOT NULL,
    obpl_score           DECIMAL(6,2)  NOT NULL,
    booking_status       VARCHAR(15) NOT NULL,
    allocation_channel   VARCHAR(25) NOT NULL,
    FOREIGN KEY (flight_leg_id) REFERENCES fact_flight_capacity(flight_leg_id),
    FOREIGN KEY (product_code) REFERENCES dim_cargo_product(product_code)
);

CREATE INDEX idx_fact_awb_leg     ON fact_shipment_bookings(flight_leg_id);
CREATE INDEX idx_fact_awb_product ON fact_shipment_bookings(product_code);
