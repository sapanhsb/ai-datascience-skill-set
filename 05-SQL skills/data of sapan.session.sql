SELECT * FROM iris LIMIT 5;

--Column Alias (iris)
SELECT Species AS flower_type,
       SepalLengthCm AS sepal_length_cm
FROM iris
LIMIT 5;


-- Table alias (Breast Cancer)
SELECT b.diagnosis, b.radius_mean
FROM breast_cancer AS b
LIMIT 5;

--column alias with an expression (Toyota)
SELECT Price, Age, Price / 1000.0 AS price_thousands
FROM toyota
LIMIT 5;

--table alias with a self join (Iris)
SELECT a.Id AS id_a, b.Id AS id_b, a.Species
FROM iris AS a
JOIN iris AS b ON a.Species = b.Species AND a.Id < b.Id
LIMIT 5;

-- Example 1: Select all columns
SELECT *
FROM iris
LIMIT 5;

-- Example 2: Select specific columns
SELECT Species, SepalLengthCm, PetalWidthCm
FROM iris
LIMIT 5;

-- Example 3: Select a calculated value
SELECT Species,
       SepalLengthCm * SepalWidthCm AS sepal_area
FROM iris
LIMIT 5;

-- Example 4: Select distinct values
SELECT DISTINCT Species
FROM iris;

-- Example 5: Select with a column alias from Toyota
SELECT FuelType,
       Price AS price_euro
FROM toyota
LIMIT 5;

-- Example 1: Distinct values in one column
SELECT DISTINCT Species
FROM iris;

-- Example 2: Distinct combinations of two columns
SELECT DISTINCT Species, PetalWidthCm
FROM iris
ORDER BY Species, PetalWidthCm;

-- Example 3: Count distinct values
SELECT COUNT(DISTINCT Species) AS species_count
FROM iris;

-- Example 4: Distinct values with a WHERE filter
SELECT DISTINCT PetalWidthCm
FROM iris
WHERE Species = 'Iris-setosa';

-- Example 5: Distinct fuel types from Toyota
SELECT DISTINCT FuelType
FROM toyota;

