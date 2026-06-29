## Query

SELECT 
    user_id, 
    COUNT(*) AS total_events_triggered
FROM server_event_logs 
WHERE created_dt >= CURRENT_DATE - INTERVAL 3 DAY
GROUP BY user_id
ORDER BY total_events_triggered DESC
LIMIT 50;

## Results
{"data":{"rows":[
[2,22286827],
[1510448,2924658],
[9138057,48205],
[9792625,43317],
[9961192,43019],
[8884147,42754],
[7531791,42388],
[8907042,42208],
[9585064,42016],
[9582582,41928],
[7609716,41168],
[8765871,39447],
[9311191,37927],
[10103903,37875],
[8977005,37696],
[8897040,36920],
[9805657,36169],
[9752024,36009],
[8142179,35358],
[9816656,34250],
[9709743,34037],
[9233925,33773],
[8044162,33497],
[9888328,33315],
[7619326,33023],
[9348180,32777],
[8689203,32571],
[9928396,32379],
[9579050,32166],
[8569933,32136],
[7903840,31869],
[9830124,31666],
[9699476,31541],
[9289413,31422],
[9583304,30781],
[8884536,30706],
[8614723,30529],
[9964083,29709],
[8172399,29540],
[8884275,29391],
[8238102,29314],
[8885270,29283],
[9784115,29258],
[9553294,29235],
[8409866,29048],
[7280473,28973],
[9825501,28970],
[9887354,28693],
[7996913,28687],
[8996648,28606]
],
"cols":[{"display_name":"user_id","source":"native","field_ref":["field","user_id",{"base-type":"type/BigInteger"}],"name":"user_id","base_type":"type/BigInteger","effective_type":"type/BigInteger"},{"display_name":"total_events_triggered","source":"native","field_ref":["field","total_events_triggered",{"base-type":"type/BigInteger"}],"name":"total_events_triggered","base_type":"type/BigInteger","effective_type":"type/BigInteger"}],"native_form":{"query":"SELECT \n    user_id, \n    COUNT(*) AS total_events_triggered\nFROM server_event_logs \nWHERE created_dt >= CURRENT_DATE - INTERVAL 3 DAY\nGROUP BY user_id\nORDER BY total_events_triggered DESC\nLIMIT 50;","params":null},"results_timezone":"Etc/UTC","results_metadata":{"columns":[{"display_name":"user_id","field_ref":["field","user_id",{"base-type":"type/BigInteger"}],"name":"user_id","base_type":"type/BigInteger","effective_type":"type/BigInteger","semantic_type":null,"fingerprint":{"global":{"distinct-count":50,"nil%":0.0},"type":{"type/Number":{"min":2.0,"q1":8409866.0,"q3":9752024.0,"max":1.0103903E7,"sd":1814874.7476339529,"avg":8727362.94}}}},{"display_name":"total_events_triggered","field_ref":["field","total_events_triggered",{"base-type":"type/BigInteger"}],"name":"total_events_triggered","base_type":"type/BigInteger","effective_type":"type/BigInteger","semantic_type":null,"fingerprint":{"global":{"distinct-count":50,"nil%":0.0},"type":{"type/Number":{"min":28606.0,"q1":29709.0,"q3":37927.0,"max":2.2286827E7,"sd":3165141.522125182,"avg":537140.68}}}}]},"insights":null},
"database_id":11,"started_at":"2026-06-24T10:00:13.359380491Z","json_query":{"type":"native","native":{"query":"SELECT \n    user_id, \n    COUNT(*) AS total_events_triggered\nFROM server_event_logs \nWHERE created_dt >= CURRENT_DATE - INTERVAL 3 DAY\nGROUP BY user_id\nORDER BY total_events_triggered DESC\nLIMIT 50;","template-tags":{}},"database":11,"middleware":{"js-int-to-string?":true,"add-default-userland-constraints?":true}},"average_execution_time":null,"status":"completed","context":"ad-hoc","row_count":50,"running_time":14847}