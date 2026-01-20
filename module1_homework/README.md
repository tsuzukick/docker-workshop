Question1

Answer: 25.3

root@0f5f420cdeff:/# pip --version
pip 25.3 from /usr/local/lib/python3.13/site-packages/pip (python 3.13)
root@0f5f420cdeff:/# exit

Question2

Answer: db:5432

Question3

Answer: 8,007

SELECT COUNT(*) 
FROM green_taxi_data
WHERE
(lpep_pickup_datetime BETWEEN '2025-11-01' and '2025-12-01')
AND
trip_distance <= 1

Question4

Answer: 2025-11-14

SELECT 
DATE(lpep_pickup_datetime),
MAX(trip_distance)
FROM green_taxi_data
WHERE trip_distance < 100
GROUP BY 1
ORDER BY 2 DESC
LIMIT 1

Question 5

Answer: East Harlem North

SELECT 
    z."Zone" as pickup_zone,
    SUM(g.total_amount) as total_amount_sum
FROM green_taxi_data g
JOIN zone z ON g."PULocationID" = z."LocationID"
WHERE DATE(g.lpep_pickup_datetime) = '2025-11-18'
GROUP BY z."Zone"
ORDER BY total_amount_sum DESC
LIMIT 1;

Question 6

Answer: Yorkville West

SELECT 
    dropoff_zone."Zone" as dropoff_zone_name,
    g.tip_amount
FROM green_taxi_data g
JOIN zone pickup_zone ON g."PULocationID" = pickup_zone."LocationID"
JOIN zone dropoff_zone ON g."DOLocationID" = dropoff_zone."LocationID"
WHERE pickup_zone."Zone" = 'East Harlem North'
    AND DATE(g.lpep_pickup_datetime) >= '2025-11-01'
    AND DATE(g.lpep_pickup_datetime) < '2025-12-01'
ORDER BY g.tip_amount DESC
LIMIT 1;

Question 7

terraform init, terraform apply -auto-approve, terraform destroy