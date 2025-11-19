CREATE TABLE Ages ( 
  name VARCHAR(128), 
  age INTEGER
);

DELETE FROM Ages;
INSERT INTO Ages (name, age) VALUES ('Rozerin', 23);
INSERT INTO Ages (name, age) VALUES ('Raithin', 35);
INSERT INTO Ages (name, age) VALUES ('Justinas', 23);
INSERT INTO Ages (name, age) VALUES ('Mahdiya', 17);
INSERT INTO Ages (name, age) VALUES ('Jamee', 31);
INSERT INTO Ages (name, age) VALUES ('Leeah', 25);
SELECT hex(name || age) AS X FROM Ages ORDER BY X;