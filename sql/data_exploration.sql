CREATE DATABASE sales_analytics;

USE sales_analytics;

USE sales_analytics;
show tables;
RENAME TABLE cleaned_superstore TO superstore;


-- 1. Check total records
SELECT COUNT(*) AS total_records
FROM superstore;

-- 2. View first 10 records
SELECT *
FROM superstore
LIMIT 10;

-- 3. Check table columns
DESCRIBE superstore;
SHOW DATABASES;