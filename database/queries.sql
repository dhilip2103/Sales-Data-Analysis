-- Total Sales
SELECT SUM(amount) AS total_sales FROM sales;

-- Sales by Category
SELECT category, SUM(amount) AS total
FROM sales
GROUP BY category;

-- Sales by Date
SELECT date, SUM(amount) AS total
FROM sales
GROUP BY date;