CREATE DATABASE IF NOT EXISTS cadbury_data_engineering_db;
USE cadbury_data_engineering_db;

CREATE TABLE IF NOT EXISTS products (
    product_id VARCHAR(10) PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    weight_grams INT NOT NULL,
    cost_price DECIMAL(10, 2) NOT NULL,
    selling_price DECIMAL(10, 2) NOT NULL,
    manufacturing_location VARCHAR(100),
    status VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS retailers (
    retailer_id VARCHAR(10) PRIMARY KEY,
    retailer_name VARCHAR(100) NOT NULL,
    retailer_type VARCHAR(50) NOT NULL,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(100) NOT NULL,
    region VARCHAR(20) NOT NULL,
    contact_number VARCHAR(20) NOT NULL,
    registration_date DATE NOT NULL,
    status VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS sales (
    sales_id VARCHAR(10) PRIMARY KEY,
    product_id VARCHAR(10) NOT NULL,
    retailer_id VARCHAR(10) NOT NULL,
    sales_date DATE NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(10, 2) NOT NULL,
    discount_percentage DECIMAL(5, 2) NOT NULL,
    payment_mode VARCHAR(20) NOT NULL,
    payment_status VARCHAR(20) NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products(product_id),
    FOREIGN KEY (retailer_id) REFERENCES retailers(retailer_id)
);

CREATE TABLE IF NOT EXISTS inventory (
    inventory_id VARCHAR(10) PRIMARY KEY,
    product_id VARCHAR(10) NOT NULL,
    warehouse_name VARCHAR(100) NOT NULL,
    warehouse_city VARCHAR(100) NOT NULL,
    opening_stock INT NOT NULL,
    received_stock INT NOT NULL,
    dispatched_stock INT NOT NULL,
    damaged_stock INT NOT NULL,
    reorder_level INT NOT NULL,
    last_updated DATE NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

CREATE TABLE IF NOT EXISTS consolidated_sales (
    sales_id VARCHAR(10) PRIMARY KEY,
    product_id VARCHAR(10) NOT NULL,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    retailer_id VARCHAR(10) NOT NULL,
    retailer_name VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(100) NOT NULL,
    region VARCHAR(20) NOT NULL,
    sales_date DATE NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(10, 2) NOT NULL,
    cost_price DECIMAL(10, 2) NOT NULL,
    gross_amount DECIMAL(14, 2) NOT NULL,
    discount_amount DECIMAL(14, 2) NOT NULL,
    net_amount DECIMAL(14, 2) NOT NULL,
    total_cost DECIMAL(14, 2) NOT NULL,
    profit DECIMAL(14, 2) NOT NULL,
    profit_margin DECIMAL(8, 2) NOT NULL,
    payment_status VARCHAR(20) NOT NULL,
    FOREIGN KEY (sales_id) REFERENCES sales(sales_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id),
    FOREIGN KEY (retailer_id) REFERENCES retailers(retailer_id)
);

CREATE TABLE IF NOT EXISTS consolidated_inventory (
    inventory_id VARCHAR(10) PRIMARY KEY,
    product_id VARCHAR(10) NOT NULL,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    warehouse_name VARCHAR(100) NOT NULL,
    warehouse_city VARCHAR(100) NOT NULL,
    opening_stock INT NOT NULL,
    received_stock INT NOT NULL,
    dispatched_stock INT NOT NULL,
    damaged_stock INT NOT NULL,
    closing_stock INT NOT NULL,
    reorder_level INT NOT NULL,
    inventory_value DECIMAL(14, 2) NOT NULL,
    stock_status VARCHAR(20) NOT NULL,
    FOREIGN KEY (inventory_id) REFERENCES inventory(inventory_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

CREATE TABLE IF NOT EXISTS rejected_products (
    source_file VARCHAR(100),
    source_row_number INT,
    record_id VARCHAR(100),
    rejection_reason TEXT,
    rejected_at DATETIME,
    batch_id VARCHAR(32),
    source_record JSON,
    normalized_record JSON
);

CREATE TABLE IF NOT EXISTS rejected_retailers LIKE rejected_products;
CREATE TABLE IF NOT EXISTS rejected_sales LIKE rejected_products;
CREATE TABLE IF NOT EXISTS rejected_inventory LIKE rejected_products;
CREATE TABLE IF NOT EXISTS consolidated_rejected_records LIKE rejected_products;

CREATE TABLE IF NOT EXISTS etl_execution_summary (
    batch_id VARCHAR(32) PRIMARY KEY,
    started_at DATETIME NOT NULL,
    completed_at DATETIME NOT NULL,
    total_extracted_records INT NOT NULL,
    total_valid_records INT NOT NULL,
    total_rejected_records INT NOT NULL,
    consolidated_sales_records INT NOT NULL,
    consolidated_inventory_records INT NOT NULL,
    execution_time_seconds DECIMAL(10, 3) NOT NULL
);
