USE cadbury_data_engineering_db;

-- 1. Retrieve all active products.
SELECT * FROM products WHERE status = 'Active';

-- 2. Retrieve all active retailers.
SELECT * FROM retailers WHERE status = 'Active';

-- 3. Products with selling prices greater than 100.
SELECT * FROM products WHERE selling_price > 100;

-- 4. Sales within a date range.
SELECT * FROM consolidated_sales
WHERE sales_date BETWEEN '2026-01-01' AND '2026-12-31';

-- 5. Products in the Chocolate category.
SELECT * FROM products WHERE category = 'Chocolate';

-- 6. Distinct product categories.
SELECT DISTINCT category FROM products ORDER BY category;

-- 7. Total sales revenue.
SELECT SUM(net_amount) AS total_net_revenue FROM consolidated_sales;

-- 8. Average transaction value.
SELECT AVG(net_amount) AS average_transaction_value FROM consolidated_sales;

-- 9. Maximum and minimum transaction values.
SELECT MAX(net_amount) AS maximum_transaction, MIN(net_amount) AS minimum_transaction
FROM consolidated_sales;

-- 10. Product-wise quantity sold.
SELECT product_id, product_name, SUM(quantity) AS quantity_sold
FROM consolidated_sales GROUP BY product_id, product_name ORDER BY quantity_sold DESC;

-- 11. Category-wise revenue.
SELECT category, SUM(net_amount) AS net_revenue
FROM consolidated_sales GROUP BY category ORDER BY net_revenue DESC;

-- 12. City-wise revenue.
SELECT city, SUM(net_amount) AS net_revenue
FROM consolidated_sales GROUP BY city ORDER BY net_revenue DESC;

-- 13. Region-wise profit.
SELECT region, SUM(profit) AS total_profit
FROM consolidated_sales GROUP BY region ORDER BY total_profit DESC;

-- 14. Top 5 revenue-generating products.
SELECT product_id, product_name, SUM(net_amount) AS net_revenue
FROM consolidated_sales GROUP BY product_id, product_name
ORDER BY net_revenue DESC LIMIT 5;

-- 15. Top 5 retailers.
SELECT retailer_id, retailer_name, SUM(net_amount) AS net_revenue
FROM consolidated_sales GROUP BY retailer_id, retailer_name
ORDER BY net_revenue DESC LIMIT 5;

-- 16. Retailers with revenue greater than 50,000.
SELECT retailer_id, retailer_name, SUM(net_amount) AS net_revenue
FROM consolidated_sales GROUP BY retailer_id, retailer_name
HAVING SUM(net_amount) > 50000 ORDER BY net_revenue DESC;

-- 17. Products generating profit greater than 10,000.
SELECT product_id, product_name, SUM(profit) AS total_profit
FROM consolidated_sales GROUP BY product_id, product_name
HAVING SUM(profit) > 10000 ORDER BY total_profit DESC;

-- 18. Sales details using three-table INNER JOIN.
SELECT s.sales_id, p.product_name, r.retailer_name, s.quantity, s.net_amount
FROM consolidated_sales AS s
INNER JOIN products AS p ON s.product_id = p.product_id
INNER JOIN retailers AS r ON s.retailer_id = r.retailer_id;

-- 19. Products without sales.
SELECT p.product_id, p.product_name
FROM products AS p
LEFT JOIN sales AS s ON p.product_id = s.product_id
WHERE s.sales_id IS NULL;

-- 20. Retailers without transactions.
SELECT r.retailer_id, r.retailer_name
FROM retailers AS r
LEFT JOIN sales AS s ON r.retailer_id = s.retailer_id
WHERE s.sales_id IS NULL;

-- 21. Month-wise sales revenue.
SELECT YEAR(sales_date) AS sales_year, MONTH(sales_date) AS sales_month,
       SUM(net_amount) AS net_revenue
FROM consolidated_sales
GROUP BY YEAR(sales_date), MONTH(sales_date)
ORDER BY sales_year, sales_month;

-- 22. Low-stock and out-of-stock inventory.
SELECT * FROM consolidated_inventory
WHERE stock_status IN ('Low Stock', 'Out of Stock');

-- 23. Warehouse-wise inventory value.
SELECT warehouse_name, SUM(inventory_value) AS inventory_value
FROM consolidated_inventory GROUP BY warehouse_name ORDER BY inventory_value DESC;

-- 24. Rejected records by source dataset.
SELECT source_file, COUNT(*) AS rejected_records
FROM consolidated_rejected_records GROUP BY source_file;

-- 25. Consolidated sales report view.
CREATE OR REPLACE VIEW vw_consolidated_sales_report AS
SELECT sales_id, product_id, product_name, category, retailer_id,
       retailer_name, city, state, region, sales_date, quantity, unit_price,
       cost_price, gross_amount, discount_amount, net_amount, total_cost,
       profit, profit_margin, payment_status
FROM consolidated_sales;
