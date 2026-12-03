-- ONS D7G7: monthly UK all-items CPI annual rates (%), Jan 2021 to Oct 2026.
-- Each array runs from January onwards. Do not mix in quarterly or annual rows.
CREATE TABLE observations(month TEXT PRIMARY KEY, rate REAL NOT NULL);
WITH snapshot(year, rates) AS (VALUES
 (2021,'[0.7,0.4,0.7,1.5,2.1,2.5,2.0,3.2,3.1,4.2,5.1,5.4]'),
 (2022,'[5.5,6.2,7.0,9.0,9.1,9.4,10.1,9.9,10.1,11.1,10.7,10.5]'),
 (2023,'[10.1,10.4,10.1,8.7,8.7,7.9,6.8,6.7,6.7,4.6,3.9,4.0]'),
 (2024,'[4.0,3.4,3.2,2.3,2.0,2.0,2.2,2.2,1.7,2.3,2.6,2.5]'),
 (2025,'[3.0,2.8,2.6,3.5,3.4,3.6,3.8,3.8,3.8,3.6,3.2,3.4]'),
 (2026,'[3.0,3.0,3.3,2.8,2.8,2.6,2.9,3.1,3.5,3.6]')
)
INSERT INTO observations
SELECT printf('%04d-%02d',year,j.key+1), j.value FROM snapshot,json_each(rates) j;

CREATE VIEW monthly AS
SELECT month, rate, round(rate-lag(rate) OVER (ORDER BY month),1) AS change_pp
FROM observations;

CREATE VIEW findings AS
WITH peak AS (SELECT month, rate FROM monthly ORDER BY rate DESC, month LIMIT 1),
first_return AS (SELECT min(m.month) AS month FROM monthly m, peak p
                 WHERE m.month > p.month AND m.rate <= 2.0)
SELECT p.month AS peak_month, p.rate AS peak_rate, f.month AS return_month,
       count(*) AS subsequent_months, sum(m.rate>2) AS months_back_above
FROM peak p CROSS JOIN first_return f JOIN monthly m ON m.month>f.month
GROUP BY p.month,p.rate,f.month;
