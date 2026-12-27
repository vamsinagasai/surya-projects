-- One price per fund per month: the first one published on or after the 5th.
-- That is what a monthly plan dated the 5th would have paid.
WITH clean AS (
    SELECT code, strptime(date, '%d-%m-%Y')::DATE AS day, nav::DOUBLE AS nav
    FROM raw
    WHERE nav::DOUBLE > 0
)
SELECT code,
       strftime(date_trunc('month', day), '%Y-%m') AS month,
       arg_min(nav, day) AS nav
FROM clean
WHERE dayofmonth(day) >= 5 AND day < DATE '2026-12-25'
GROUP BY code, month
ORDER BY code, month
