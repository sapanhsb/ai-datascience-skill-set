-- Check that every table loaded
SELECT name FROM sqlite_master WHERE type = 'table';

-- Preview the Iris dataset
SELECT * FROM iris LIMIT 5;
