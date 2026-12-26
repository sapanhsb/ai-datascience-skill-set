-- 1. Count of flowers per species
SELECT Species, COUNT(*) AS flower_count
FROM iris
GROUP BY Species;

-- 2. Average measurements per species
SELECT Species,
       AVG(SepalLengthCm) AS avg_sepal_length,
       AVG(PetalLengthCm) AS avg_petal_length
FROM iris
GROUP BY Species;

-- 3. Min and max petal width per species
SELECT Species,
       MIN(PetalWidthCm) AS min_petal_width,
       MAX(PetalWidthCm) AS max_petal_width
FROM iris
GROUP BY Species;

-- 4. Filter groups with HAVING (applies after grouping)
SELECT Species, AVG(SepalWidthCm) AS avg_sepal_width
FROM iris
GROUP BY Species
HAVING AVG(SepalWidthCm) > 3.0;

--5. total petallengthcm per species
SELECT Species, SUM(PetalLengthCm) AS total
FROM iris
GROUP BY Species;

--6. 
SELECT Species, AVG(PetalWidthCm)
FROM iris
GROUP BY Species
HAVING AVG(PetalWidthCm) < 1.0;