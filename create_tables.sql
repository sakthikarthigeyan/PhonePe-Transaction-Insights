-- Aggregated Transaction Table
CREATE TABLE aggregated_transaction (
    state VARCHAR(100),
    year INT,
    quarter INT,
    transaction_type VARCHAR(100),
    transaction_count BIGINT,
    transaction_amount DOUBLE
);

-- Aggregated User Table
CREATE TABLE aggregated_user (
    state VARCHAR(100),
    year INT,
    quarter INT,
    brand VARCHAR(100),
    user_count BIGINT
);

-- Aggregated Insurance Table
CREATE TABLE aggregated_insurance (
    state VARCHAR(100),
    year INT,
    quarter INT,
    insurance_type VARCHAR(100),
    insurance_count BIGINT,
    insurance_amount DOUBLE
);

-- Top States Table
CREATE TABLE top_map (
    state VARCHAR(100),
    year INT,
    quarter INT,
    total_amount DOUBLE
);