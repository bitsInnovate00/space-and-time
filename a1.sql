CREATE TABLE IF NOT EXISTS customer whoose name start with a (
customer_id TEXT,
customer_name TEXT PRIMARY KEY,
city TEXT,
grade TEXT,
salesman_id TEXT
);
INSERT INTO customer(customer_id,name,city,grade,salseman_id) VALUES
('1001','aabel','india','100','5006'),
('1002','aiden','canada','200','5003'),
('1003','alfred','pakistan','500','5001'),
('1004','aditya','new york','300','5004'),
('1005','aayush','athens','400','5002');

CREATE TABLE IF NOT EXISTS products(
product_no TEXT PRIMARY KEY,
purchase_amount TEXT,
product_date TEXT,
customer_id TEXT,
salesman_id TEXT,
countries_products are exported
);
INSERT INTO customer(product_no,purchase_amount,productr_date,customer_id,salseman_id,countries_products are exported) VALUES
('10091','150.89','2012-10-4','3100','5006','england'),
('10092','66.8','2012-11-8','3200','5003','argentina'),
('10093','578.67','2012-6-17','3500','5001','india'),
('10094','34.789','2012-5-23','3300','5004','afghanistan'),
('10095','780.90','2012-7-14','3400','5002','portugal');