-- Official Bank Rate (%), Bank of England Database, retrieved 31 December 2026.
-- The last change before 2020 sets the initial rate. Dates take effect inclusively.
CREATE TABLE changes (
  effective TEXT PRIMARY KEY NOT NULL,
  rate REAL NOT NULL CHECK (rate BETWEEN 0 AND 100)
);
INSERT INTO changes VALUES
('2018-08-02', 0.75),
('2020-03-11', 0.25),
('2020-03-19', 0.10),
('2021-12-16', 0.25),
('2022-02-03', 0.50),
('2022-03-17', 0.75),
('2022-05-05', 1.00),
('2022-06-16', 1.25),
('2022-08-04', 1.75),
('2022-09-22', 2.25),
('2022-11-03', 3.00),
('2022-12-15', 3.50),
('2023-02-02', 4.00),
('2023-03-23', 4.25),
('2023-05-11', 4.50),
('2023-06-22', 5.00),
('2023-08-03', 5.25),
('2024-08-01', 5.00),
('2024-11-07', 4.75),
('2025-02-06', 4.50),
('2025-05-08', 4.25),
('2025-08-07', 4.00),
('2025-12-18', 3.75);

-- Intersect each rate's half-open validity interval with each budget year.
CREATE VIEW periods AS
WITH policy AS (
  SELECT effective, lead(effective,1,'2026-01-01') OVER (ORDER BY effective) AS until_day,
         rate FROM changes
), years(y) AS (VALUES (2020),(2021),(2022),(2023),(2024),(2025)),
bounds AS (
  SELECT y, y || '-01-01' AS jan, (y+1) || '-01-01' AS next_jan FROM years
), clipped AS (
  SELECT y, max(effective,jan) AS start_date, min(until_day,next_jan) AS stop_date, rate
  FROM policy JOIN bounds ON effective < next_jan AND until_day > jan
)
SELECT *, CAST(julianday(stop_date)-julianday(start_date) AS INTEGER) AS days
FROM clipped;

CREATE VIEW budgets AS
WITH annual AS (
  SELECT y, sum(days) AS days_in_year,
         max(CASE WHEN start_date = y || '-01-01' THEN rate END) AS opening,
         sum(rate * days) / sum(days) AS weighted
  FROM periods GROUP BY y
)
SELECT *, (weighted - opening) AS gap_pp FROM annual;
