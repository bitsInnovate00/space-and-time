CREATE TABLE IF NOT EXISTS salesman(
salesman_id TEXT PRIMARY KEY,
name TEXT,
city TEXT,
commision TEXT
);
INSERT INTO salesman(salesman_id,name,city,commision) VALUES
('11','smith','london','0.15'),
('12','jhons','paris','0.13'),
('13','blake','paris','0.11'),
('14','clarke','london','0.12'),
('15','adams','athens','0.10');

CREATE TABLE IF NOT EXISTS customer(
customer_id TEXT,
customer_name TEXT PRIMARY KEY,
city TEXT,
grade TEXT,
salesman_id TEXT
);
INSERT INTO customer(customer_id,name,city,grade,salseman_id) VALUES
('1001','joseph','india','100','5006'),
('1002','charlie','canada','200','5003'),
('1003','alfred','pakistan','500','5001'),
('1004','jacob','new york','300','5004'),
('1005','clark','athens','400','5002');

CREATE TABLE IF NOT EXISTS orders(
order_no TEXT PRIMARY KEY,
purchase_amount TEXT,
order_date TEXT,
customer_id TEXT,
salesman_id TEXT
);
INSERT INTO customer(order_no,purchase_amount,order_date,customer_id,salseman_id) VALUES
('10091','150.89','2012-10-4','3100','5006'),
('10092','66.8','2012-11-8','3200','5003'),
('10093','578.67','2012-6-17','3500','5001'),
('10094','34.789','2012-5-23','3300','5004'),
('10095','780.90','2012-7-14','3400','5002');

SELECT customer.customer_name,salesman.name,salesman.city FROM customer
JOIN salesman ON customer.city=salesman.city;

SELECT customer.customer_name,salesman.name FROM customer
JOIN salesman ON customer.salesman_id=salesman.salesman_id;
SELECT orders.order_no,customer.customer_name,orders.customer_id,orders.salesman_id FROM orders
JOIN customer ON orders.customer__id=customer.customer_id
JOIN salesman ON orders.salesman__id=salesman.salesman_id
WHERE customer.city <> salesman.city;

SELECT orders.order_no,customer.customer_name FROM ORDERS
JOIN salesman ON orders.salesman_id=salesman.salesman_id
WHERE customer.city <> salesman.city;

SELECT orders.order_no,customer.customer_name FROM ORDERS
JOIN customer ON orders.customer__id=customer.customer_id;

SELECT customer.customer_name AS "customer",customer.grade AS "grade" FROM ORDERS
JOIN salesman ON orders.salesman_id=salesman.salesman_id
JOIN customer ON orders.customer__id=customer.customer_id