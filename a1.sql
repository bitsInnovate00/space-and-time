CREATE TABLE salesman1(
ID INTEGER PRIMARY KEY,
NAME TEXT,
CITY TEXT
COMMISION TEXT
SALARY TEXT
);
INSERT INTO salesman1(Salesman_id,NAME,COMMISION,CITY,SALARY) VALUES
('1001','smith','london',0.15,8,000),
('1002','jhons','paris',0.11,10,000),
('1003','blake','paris',0.13,12,000),
('1004','clarke','london',0.14,5,000),
('1005','adams','athens',0.12,10,000);
SELECT * FROM salesman1;

CREATE TABLE IF NOT EXISTS orders(
ord_no TEXT PRIMARY KEY,
purch_amt REAL,
ord_dare TEXT,
customer_id TEXT,
salseman_id TEXT
);
INSERT INTO orders(ord_no,purch_amt,ord_dare,customer_id,salseman_id) VALUES
('1331',130.4,'2012-10-05','3002',5006),
('1332',34.7,'2012-9-10','3004'5008),
('1333',89.6,'2012-10-05','3008'5004),
('1334','67.1,'2012-8-17','3006'5003),
('1335',122.9,'2012-9-10''3005'5002);
SELECT * FROM salesman;
SELECT name,commision
FROM salseman;