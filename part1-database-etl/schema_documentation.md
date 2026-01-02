## Entity–Relationship Description

## ENTITY: customers

Purpose:
Stores information about customers who place orders on the FlexiMart platform.

Attributes:

customer_id (INT, PK): Unique identifier for each customer
first_name (VARCHAR): Customer’s first name
last_name (VARCHAR): Customer’s last name
email (VARCHAR, UNIQUE): Customer’s email address
phone (VARCHAR): Customer’s contact number
city (VARCHAR): City of residence
registration_date (DATE): Date when the customer registered

Relationships:
One customer can place many orders (1:M relationship with orders)


## ENTITY: products

Purpose:
Stores details of products available for sale.

Attributes:

product_id (INT, PK): Unique product identifier
product_name (VARCHAR): Name of the product
category (VARCHAR): Product category
price (DECIMAL): Price of the product
stock_quantity (INT): Available stock

Relationships:
One product can appear in many order items (1:M with order_items)

## ENTITY: orders

Purpose:
Represents a customer’s order.

Attributes:

order_id (INT, PK): Unique order identifier
customer_id (INT, FK): References customers.customer_id
order_date (DATE): Date of order
total_amount (DECIMAL): Total value of the order
status (VARCHAR): Order status

Relationships:
Many orders belong to one custome
One order can have many order items

## ENTITY: order_items

Purpose:
Stores item-level details for each order.

Attributes:

order_item_id (INT, PK): Unique identifier
order_id (INT, FK): References orders.order_id
product_id (INT, FK): References products.product_id
quantity (INT): Quantity ordered
unit_price (DECIMAL): Price per unit
subtotal (DECIMAL): Quantity × unit price


## Normalization Explanation (3NF):
Third Normal Form (3NF) is used in the design of the database schema to guarantee data integrity and remove duplication.
Every table in this layout has a primary key, and all non-key attributes are entirely functionally reliant on that primary key. In the customers table, for instance, fields like first_name, email, and city rely just on customer_id. Second Normal Form (2NF) is satisfied as there are no characteristics relying on other non-key ones.
Fulfilling Third Normal Form, the schema also prevents transitive dependencies. For example, the products table only stores product information like product_name, category, and price; this information isn't repeated in orders or order_items. Likewise, foreign keys are used to access customer data kept only in the customers table.
This design stops update errors (like changing a product price in many places), insert errors (like adding a product without a purchase), and delete errors (like deleting an order but keeping the customer data). The schema guarantees consistency, scalability, and effective storage by dividing things into reasonable tables and connecting them using foreign keys.


## Sample Data Representation
customers
customer_id	first_name	last_name	email	city
1	Rahul	Sharma	rahul.sharma@gmail.com
	Bangalore
2	Priya	Patel	priya.patel@yahoo.com
	Mumbai

products
product_id	product_name	category	price
1	Samsung Galaxy S21	Electronics	45999.00
2	Nike Running Shoes	Fashion	3499.00

orders
order_id	customer_id	order_date	total_amount
1	1	2024-01-15	45999.00
2	2	2024-01-16	6998.00

order_items
order_item_id	order_id	product_id	quantity	subtotal
1	1	1	1	45999.00
2	2	2	2	6998.00