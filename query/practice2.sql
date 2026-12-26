SELECT * FROM prices
    --WHERE series_id
    WHERE series_id = :series_id
    ORDER BY starts_at DESC
    LIMIT 5;