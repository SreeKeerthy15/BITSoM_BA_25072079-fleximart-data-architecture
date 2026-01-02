INSERT INTO dim_date VALUES
(20240101,'2024-01-01','Monday',1,1,'January','Q1',2024,false),
(20240102,'2024-01-02','Tuesday',2,1,'January','Q1',2024,false),
(20240103,'2024-01-03','Wednesday',3,1,'January','Q1',2024,false),
(20240104,'2024-01-04','Thursday',4,1,'January','Q1',2024,false),
(20240105,'2024-01-05','Friday',5,1,'January','Q1',2024,false),
(20240106,'2024-01-06','Saturday',6,1,'January','Q1',2024,true),
(20240107,'2024-01-07','Sunday',7,1,'January','Q1',2024,true),

(20240113,'2024-01-13','Saturday',13,1,'January','Q1',2024,true),
(20240114,'2024-01-14','Sunday',14,1,'January','Q1',2024,true),
(20240115,'2024-01-15','Monday',15,1,'January','Q1',2024,false),

(20240201,'2024-02-01','Thursday',1,2,'February','Q1',2024,false),
(20240202,'2024-02-02','Friday',2,2,'February','Q1',2024,false),
(20240203,'2024-02-03','Saturday',3,2,'February','Q1',2024,true),
(20240204,'2024-02-04','Sunday',4,2,'February','Q1',2024,true),
(20240205,'2024-02-05','Monday',5,2,'February','Q1',2024,false);



INSERT INTO dim_product (product_id, product_name, category, subcategory, unit_price) VALUES
('P001','Laptop Pro','Electronics','Laptop',85000),
('P002','Smartphone X','Electronics','Mobile',45000),
('P003','Bluetooth Headset','Electronics','Audio',2500),
('P004','LED TV 55','Electronics','Television',65000),
('P005','Smart Watch','Electronics','Wearable',12000),

('P006','Running Shoes','Fashion','Footwear',3500),
('P007','Jeans','Fashion','Clothing',2500),
('P008','Jacket','Fashion','Clothing',4500),
('P009','Sneakers','Fashion','Footwear',5000),
('P010','T-Shirt','Fashion','Clothing',1200),

('P011','Rice 5kg','Groceries','Food',650),
('P012','Cooking Oil','Groceries','Food',1100),
('P013','Sugar 2kg','Groceries','Food',180),
('P014','Coffee Powder','Groceries','Beverage',550),
('P015','Snacks Pack','Groceries','Snacks',300);


INSERT INTO dim_customer (customer_id, customer_name, city, state, customer_segment) VALUES
('C001','Rahul Sharma','Bangalore','Karnataka','Retail'),
('C002','Priya Patel','Mumbai','Maharashtra','Retail'),
('C003','Amit Kumar','Delhi','Delhi','Corporate'),
('C004','Sneha Reddy','Hyderabad','Telangana','Retail'),

('C005','Vikram Singh','Jaipur','Rajasthan','Wholesale'),
('C006','Anjali Mehta','Mumbai','Maharashtra','Retail'),
('C007','Ravi Verma','Pune','Maharashtra','Corporate'),
('C008','Pooja Iyer','Bangalore','Karnataka','Retail'),

('C009','Karthik Nair','Kochi','Kerala','Retail'),
('C010','Deepa Gupta','Delhi','Delhi','Wholesale'),
('C011','Arjun Rao','Hyderabad','Telangana','Retail'),
('C012','Lakshmi Krishnan','Chennai','Tamil Nadu','Corporate');


INSERT INTO fact_sales
(date_key, product_key, customer_key, quantity_sold, unit_price, discount_amount, total_amount)
VALUES
(20240106,1,1,1,85000,5000,80000),
(20240106,2,2,2,45000,0,90000),
(20240107,6,3,3,3500,500,10000),
(20240107,7,4,2,2500,0,5000),
(20240113,3,5,4,2500,0,10000),
(20240114,4,6,1,65000,5000,60000),
(20240115,5,7,2,12000,0,24000),

(20240203,8,8,3,4500,0,13500),
(20240203,9,9,2,5000,500,9500),
(20240204,10,10,5,1200,0,6000),
(20240204,11,11,10,650,0,6500),
(20240205,12,12,3,1100,0,3300),

(20240101,13,1,6,180,0,1080),
(20240102,14,2,2,550,0,1100),
(20240103,15,3,4,300,0,1200),

(20240104,1,4,1,85000,0,85000),
(20240105,2,5,1,45000,2000,43000),
(20240106,3,6,2,2500,0,5000),
(20240107,4,7,1,65000,0,65000),
(20240113,5,8,1,12000,0,12000),

(20240114,6,9,2,3500,0,7000),
(20240115,7,10,3,2500,0,7500),
(20240201,8,11,2,4500,0,9000),
(20240202,9,12,1,5000,0,5000),
(20240203,10,1,4,1200,0,4800),
(20240204,11,2,8,650,0,5200),
(20240205,12,3,2,1100,0,2200),
(20240106,13,4,10,180,0,1800),
(20240107,14,5,3,550,0,1650),
(20240113,15,6,5,300,0,1500),
(20240114,1,7,1,85000,10000,75000),
(20240115,2,8,1,45000,0,45000),
(20240203,3,9,2,2500,0,5000),
(20240204,4,10,1,65000,0,65000),
(20240205,5,11,2,12000,0,24000),
(20240106,6,12,3,3500,0,10500),
(20240107,7,1,2,2500,0,5000),
(20240113,8,2,1,4500,0,4500),
(20240114,9,3,2,5000,0,10000);
