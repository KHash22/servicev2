SELECT s.location, p.starts_at, p.price, s.unit
    FROM prices AS p
    JOIN series AS s ON s.id = p.series_id
    WHERE s.id = :series_id
    ORDER BY p.starts_at DESC
    LIMIT 100
