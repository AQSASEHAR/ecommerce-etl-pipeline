-- 1. Total revenue by product
-- Only completed orders are included.

SELECT
    p.product_id,
    p.product_name,
    SUM(o.quantity) AS total_quantity_sold,
    p.price,
    SUM(o.quantity * p.price) AS total_revenue
FROM orders o
JOIN products p
    ON o.product_id = p.product_id
WHERE o.order_status = 'Completed'
GROUP BY
    p.product_id,
    p.product_name,
    p.price
ORDER BY total_revenue DESC;

-- 2. Total revenue by product category

SELECT
    p.category,
    SUM(o.quantity) AS total_quantity_sold,
    SUM(o.quantity * p.price) AS total_revenue
FROM orders o
JOIN products p
    ON o.product_id = p.product_id
WHERE o.order_status = 'Completed'
GROUP BY p.category
ORDER BY total_revenue DESC;

-- 3. Monthly revenue from completed orders

SELECT
    DATE_TRUNC('month', o.order_date)::DATE AS order_month,
    SUM(o.quantity * p.price) AS total_revenue,
    COUNT(DISTINCT o.order_id) AS total_orders
FROM orders o
JOIN products p
    ON o.product_id = p.product_id
WHERE o.order_status = 'Completed'
GROUP BY DATE_TRUNC('month', o.order_date)
ORDER BY order_month;

-- 4. Top 5 customers by estimated spending

SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    SUM(o.quantity * p.price) AS total_spending,
    COUNT(DISTINCT o.order_id) AS total_orders
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN products p
    ON o.product_id = p.product_id
WHERE o.order_status = 'Completed'
GROUP BY
    c.customer_id,
    c.first_name,
    c.last_name
ORDER BY total_spending DESC
LIMIT 5;

-- 5. Order count and quantity by order status

SELECT
    order_status,
    COUNT(*) AS total_orders,
    SUM(quantity) AS total_quantity
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC;

-- 6. Daily order trends

SELECT
    order_date,
    COUNT(*) AS total_orders,
    SUM(quantity) AS total_quantity
FROM orders
GROUP BY order_date
ORDER BY order_date;

-- 7. Customers who have never placed an order

SELECT
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email
FROM customers c
LEFT JOIN orders o
    ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL
ORDER BY c.customer_id;

-- 8. Products that have never been ordered

SELECT
    p.product_id,
    p.product_name,
    p.category
FROM products p
LEFT JOIN orders o
    ON p.product_id = o.product_id
WHERE o.order_id IS NULL
ORDER BY p.product_id;

-- 9. Average order value for completed orders

SELECT
    COUNT(DISTINCT o.order_id) AS total_completed_orders,
    SUM(o.quantity * p.price) AS total_revenue,
    ROUND(
        SUM(o.quantity * p.price) /
        COUNT(DISTINCT o.order_id),
        2
    ) AS average_order_value
FROM orders o
JOIN products p
    ON o.product_id = p.product_id
WHERE o.order_status = 'Completed';

-- 10. Revenue by order status

SELECT
    o.order_status,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(o.quantity * p.price) AS total_revenue
FROM orders o
JOIN products p
    ON o.product_id = p.product_id
GROUP BY o.order_status
ORDER BY total_revenue DESC;