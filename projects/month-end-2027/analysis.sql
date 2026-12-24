-- The caller loads the frozen GOV.UK extract into holidays(division,day,title).
CREATE VIEW daily AS
WITH RECURSIVE dates(d) AS (
  VALUES('2027-01-01') UNION ALL
  SELECT date(d,'+1 day') FROM dates WHERE d < '2027-12-31'
), regions AS (SELECT DISTINCT division FROM holidays)
SELECT r.division, d AS day, substr(d,1,7) AS month, h.title,
       strftime('%w',d) NOT IN ('0','6') AS weekday,
       (strftime('%w',d) NOT IN ('0','6') AND h.day IS NULL) AS working
FROM dates CROSS JOIN regions r LEFT JOIN holidays h
  ON h.division = r.division AND h.day = d;

CREATE VIEW schedule AS
WITH ends AS (
 SELECT division,month,max(day) AS calendar_end,
        max(CASE WHEN weekday THEN day END) AS weekday_end,
        max(CASE WHEN working THEN day END) AS close_day,
        sum(working) AS working_days FROM daily GROUP BY division,month
)
SELECT *,CAST(julianday(calendar_end)-julianday(close_day) AS INTEGER) AS days_earlier,
       CASE WHEN close_day < weekday_end THEN 'Bank holiday'
            WHEN close_day < calendar_end THEN 'Weekend' ELSE 'No change' END AS reason
FROM ends;
