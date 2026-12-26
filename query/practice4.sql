SELECT location, product, price, unit, minutes FROM price_history
WHERE location = 'TORONTO'
AND product LIKE 'day_ahead%'
LIMIT 50;