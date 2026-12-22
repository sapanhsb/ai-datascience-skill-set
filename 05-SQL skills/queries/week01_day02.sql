-- 1. Sort results (ASC is the default, DESC reverses it)
SELECT Id, SepalLengthCm FROM iris
ORDER BY SepalLengthCm DESC
LIMIT 5;

-- 2. Unique values only
SELECT DISTINCT Species FROM iris;

-- 3. Match a list of values
SELECT * FROM iris
WHERE Species IN ('Iris-setosa', 'Iris-virginica');

-- 4. Range filter (inclusive of both ends)
SELECT * FROM iris
WHERE PetalWidthCm BETWEEN 0.5 AND 1.0;

-- 5. Pattern match (% = any characters)
SELECT DISTINCT Species FROM iris
WHERE Species LIKE '%versicolor';


SELECT ID,PetalLengthCm,Species FROM iris
ORDER BY PetalLengthCm DESC
LIMIT 10;

SELECT COUNT(*) AS row_count FROM iris
WHERE SepalWidthCm BETWEEN 3 AND 3.5;