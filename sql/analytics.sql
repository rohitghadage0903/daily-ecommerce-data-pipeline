
USE ecommerce_db;

SELECT COUNT(*) AS total_products FROM products;
SELECT COUNT(*) AS total_users FROM users;
SELECT COUNT(*) AS total_carts FROM carts;

SELECT
    category,
    COUNT(*) AS total_products
FROM products
GROUP BY category
ORDER BY total_products DESC;

SELECT
    ROUND(AVG(price), 2) AS average_price,
    MAX(price) AS highest_price,
    MIN(price) AS lowest_price
FROM products;

SELECT
    title,
    category,
    price
FROM products
ORDER BY price DESC
LIMIT 10;

SELECT
    CASE
        WHEN stock = 0 THEN 'Out of Stock'
        WHEN stock <= 10 THEN 'Low Stock'
        ELSE 'Available'
    END AS stock_status,
    COUNT(*) AS total_products
FROM products
GROUP BY stock_status;

SELECT
    gender,
    COUNT(*) AS total_users
FROM users
GROUP BY gender;

SELECT
    COUNT(*) AS total_carts,
    ROUND(SUM(total), 2) AS total_cart_value,
    ROUND(AVG(total), 2) AS average_cart_value,
    MAX(total) AS highest_cart_value
FROM carts;

SELECT
    id AS cart_id,
    userId,
    total,
    discountedTotal,
    totalProducts,
    totalQuantity
FROM carts
ORDER BY total DESC
LIMIT 10;

SELECT
    u.id AS user_id,
    CONCAT(u.firstName, ' ', u.lastName) AS customer_name,
    u.email,
    c.id AS cart_id,
    c.total,
    c.discountedTotal,
    c.totalProducts
FROM users u
INNER JOIN carts c
    ON u.id = c.userId
ORDER BY c.total DESC;
