-- 1. See all columns and rows (use with care on large tables)
SELECT * FROM iris LIMIT 10;

-- 2. Pick specific columns
SELECT Species, SepalLengthCm, PetalLengthCm FROM iris LIMIT 10;

-- 3. Filter rows
SELECT * FROM iris WHERE Species = 'Iris-setosa';

-- 4. Numeric filter
SELECT * FROM iris WHERE PetalLengthCm > 5.0;

-- 5. Combine conditions
SELECT * FROM iris WHERE Species = 'Iris-virginica' AND SepalWidthCm >= 3.0;

-- 6. Rename a column for readability
SELECT Species, SepalLengthCm AS sepal_length FROM iris LIMIT 5;

-- 7. Numeric Filter
SELECT * FROM iris WHERE PetalWidthCm > 1.5;

--8. 
SELECT ID, SPECIES FROM iris WHERE SepalLengthCm < 4.5;


SELECT Species, COUNT(*) AS row_count
FROM iris
GROUP BY Species;


SELECT COUNT(*) AS row_count
FROM iris
WHERE Species = 'Iris-versicolor' AND PetalWidthCm > 1.5;
