# Star Schema Design for FlexiMart Data Warehouse

## Section 1: Schema Overview

The FlexiMart data warehouse is designed using a **star schema** to support efficient analytical queries on historical sales data. The schema consists of one central fact table surrounded by multiple dimension tables.

---

### FACT TABLE: `fact_sales`

**Grain:**  
One row per product per order line item.

**Business Process:**  
Sales transactions.

**Measures (Numeric Facts):**
- `quantity_sold`: Number of units sold
- `unit_price`: Price per unit at the time of sale
- `discount_amount`: Discount applied on the item
- `total_amount`: Final amount (quantity × unit_price − discount)

**Foreign Keys:**
- `date_key` → `dim_date`
- `product_key` → `dim_product`
- `customer_key` → `dim_customer`

---

### DIMENSION TABLE: `dim_date`

**Purpose:**  
Supports time-based analysis of sales.

**Type:**  
Conformed dimension.

**Attributes:**
- `date_key` (PK): Surrogate key in YYYYMMDD format
- `full_date`: Actual calendar date
- `day_of_week`: Monday, Tuesday, etc.
- `month`: Numeric month (1–12)
- `month_name`: January, February, etc.
- `quarter`: Q1, Q2, Q3, Q4
- `year`: Calendar year
- `is_weekend`: Boolean indicator

---

### DIMENSION TABLE: `dim_product`

**Purpose:**  
Stores descriptive information about products.

**Attributes:**
- `product_key` (PK): Surrogate key
- `product_id`: Business product identifier
- `product_name`: Name of the product
- `category`: Product category (Electronics, Fashion, etc.)
- `brand`: Product brand
- `price_range`: Price band for analysis

---

### DIMENSION TABLE: `dim_customer`

**Purpose:**  
Stores customer-related attributes for customer analysis.

**Attributes:**
- `customer_key` (PK): Surrogate key
- `customer_id`: Business customer identifier
- `customer_name`: Full name of customer
- `city`: City of residence
- `region`: Geographic region
- `registration_date`: Customer registration date

---

## Section 2: Design Decisions

The chosen granularity of one row per product per order line item allows the data warehouse to capture the most detailed level of sales activity. This enables accurate analysis of product-level performance, customer buying behavior, and time-based trends without losing transactional detail.

Surrogate keys are used instead of natural business keys to ensure stability and performance. Business keys such as product IDs or customer IDs may change over time, whereas surrogate keys remain constant, simplifying joins and improving query efficiency.

This star schema design supports both drill-down and roll-up operations. Analysts can drill down from yearly sales to quarterly, monthly, or daily sales using the date dimension, or roll up product-level sales to category-level summaries. The denormalized structure minimizes joins, making analytical queries faster and easier to write.

---

## Section 3: Sample Data Flow

**Source Transaction:**  
Order #101, Customer “John Doe”, Product “Laptop”, Quantity: 2, Price: 50000

---

**Data Warehouse Representation:**

**fact_sales**
{
date_key: 20240115,
product_key: 5,
customer_key: 12,
quantity_sold: 2,
unit_price: 50000,
discount_amount: 0,
total_amount: 100000
}


**dim_date**
{
date_key: 20240115,
full_date: '2024-01-15',
month: 1,
month_name: 'January',
quarter: 'Q1',
year: 2024
}


**dim_product**
{
product_key: 5,
product_name: 'Laptop',
category: 'Electronics'
}


**dim_customer**
{
customer_key: 12,
customer_name: 'John Doe',
city: 'Mumbai'
}


This flow demonstrates how transactional data is transformed into a dimensional model optimized for analytics.
