
## Query
SELECT DISTINCT event_name 
FROM server_event_logs 
WHERE created_dt >= CURRENT_DATE - INTERVAL 30 DAY;


## Results
Saved in the file `last_30_days_distinct_events.json`

