-- JadeTableDefinition: Database schema for BoundaryApp
--
-- JadeTableDefinition defines the persistent storage schema
-- for processed records and processing metrics.

CREATE TABLE IF NOT EXISTS processed_records (
    id SERIAL PRIMARY KEY,
    -- JadeTableDefinition: record storage
    input_key TEXT NOT NULL,
    output_value TEXT NOT NULL,
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS processing_runs (
    id SERIAL PRIMARY KEY,
    -- JadeTableDefinition: run metrics
    records_count INTEGER NOT NULL,
    errors_count INTEGER DEFAULT 0,
    duration_ms INTEGER,
    started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
