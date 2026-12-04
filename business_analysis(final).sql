USE flipkart_analytics;

SHOW TABLES;
DESCRIBE products;

DESCRIBE category_catalog;

DESCRIBE seller_performance;


SELECT
    COUNT(*) AS total_products,
    COUNT(DISTINCT brand) AS total_brands,
    COUNT(DISTINCT category) AS total_categories,
    COUNT(DISTINCT seller_name) AS total_sellers,
    ROUND(AVG(rating), 2) AS average_rating,
    ROUND(AVG(discount_percentage), 2) AS average_discount,
    ROUND(AVG(discount_price), 2) AS average_selling_price
FROM products;


SELECT
    category,
    COUNT(*) AS total_products,
    ROUND(AVG(discount_price), 2) AS average_price,
    ROUND(AVG(rating), 2) AS average_rating,
    ROUND(AVG(discount_percentage), 2) AS average_discount
FROM products
GROUP BY category
ORDER BY total_products DESC;


SELECT
    brand,
    COUNT(*) AS total_products,
    ROUND(AVG(rating), 2) AS average_rating,
    SUM(num_reviews) AS total_reviews
FROM products
GROUP BY brand
ORDER BY total_products DESC
LIMIT 10;


SELECT
    seller_name,
    COUNT(*) AS total_products,
    ROUND(AVG(rating), 2) AS average_rating,
    SUM(num_reviews) AS total_reviews
FROM products
GROUP BY seller_name
ORDER BY average_rating DESC;


SELECT
    stock_status,
    COUNT(*) AS total_products,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM products), 2
    ) AS percentage
FROM products
GROUP BY stock_status;



SELECT COUNT(*) AS unique_products
FROM (
    SELECT product_id FROM products
    UNION
    SELECT product_id FROM category_catalog
    UNION
    SELECT product_id FROM seller_performance
) AS combined_products;




SELECT
    'Products vs Category' AS comparison,
    COUNT(DISTINCT p.product_id) AS matching_ids
FROM products p
INNER JOIN category_catalog c
    ON p.product_id = c.product_id

UNION ALL

SELECT
    'Products vs Seller',
    COUNT(DISTINCT p.product_id)
FROM products p
INNER JOIN seller_performance s
    ON p.product_id = s.product_id

UNION ALL

SELECT
    'Category vs Seller',
    COUNT(DISTINCT c.product_id)
FROM category_catalog c
INNER JOIN seller_performance s
    ON c.product_id = s.product_id;
    
    
SELECT
    'Products' AS dataset,
    COUNT(*) AS total_records,
    COUNT(DISTINCT product_id) AS unique_ids
FROM products

UNION ALL

SELECT
    'Category Catalog',
    COUNT(*),
    COUNT(DISTINCT product_id)
FROM category_catalog

UNION ALL

SELECT
    'Seller Performance',
    COUNT(*),
    COUNT(DISTINCT product_id)
FROM seller_performance;



SELECT COUNT(DISTINCT product_id) AS total_unique_products
FROM (
    SELECT product_id FROM products
    UNION ALL
    SELECT product_id FROM category_catalog
    UNION ALL
    SELECT product_id FROM seller_performance
) AS combined;

USE flipkart_analytics;

DESCRIBE products;

DESCRIBE category_catalog;

DESCRIBE seller_performance;