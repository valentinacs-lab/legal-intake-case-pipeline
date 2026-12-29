-- Embudo por canal
SELECT canal, COUNT(*) AS leads, SUM(agendo_consulta) AS consultas, SUM(contrato) AS contratos,
       ROUND(1.0*SUM(contrato)/COUNT(*),3) AS pct_contrato
FROM leads GROUP BY canal ORDER BY pct_contrato DESC;
-- Contratación según tiempo de respuesta
SELECT CASE WHEN tiempo_respuesta_min<=60 THEN '<=1h' WHEN tiempo_respuesta_min<=240 THEN '1-4h' ELSE '>4h' END AS banda,
       COUNT(*) AS leads, ROUND(AVG(contrato),3) AS pct_contrato FROM leads GROUP BY 1;
