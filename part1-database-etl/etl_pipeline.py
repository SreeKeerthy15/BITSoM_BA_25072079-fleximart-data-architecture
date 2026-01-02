import mysql.connector
import pandas as pd

def to_sql_value(value):
    """
    Convert pandas NaN to None for MySQL compatibility
    """
    if pd.isna(value):
        return None
    return value


def load_and_fix_csv(path):
    # Read file as single column
    df = pd.read_csv(path, header=None)

    # Remove surrounding quotes
    df[0] = df[0].str.strip('"')

    # Split by comma into proper columns
    df = df[0].str.split(",", expand=True)

    # First row is header
    df.columns = df.iloc[0]
    df = df[1:]

    return df.reset_index(drop=True)


# -------- EXTRACT PHASE --------
customers = load_and_fix_csv("data/customers_raw.csv")
products = load_and_fix_csv("data/products_raw.csv")
sales = load_and_fix_csv("data/sales_raw.csv")

print("Customers:", customers.shape)
print("Products:", products.shape)
print("Sales:", sales.shape)

print("\nCustomer columns:")
print(customers.columns.tolist())

# -------- TRANSFORM PHASE : CUSTOMERS --------

customers_before = len(customers)

# 1. Remove duplicate customers based on customer_id
customers = customers.drop_duplicates(subset=['customer_id'])

# 2. Remove rows with missing email
customers = customers[customers['email'].notna() & (customers['email'] != "")]

# 3. Standardize phone numbers to +91-XXXXXXXXXX
def clean_phone(phone):
    if pd.isna(phone):
        return None
    digits = ''.join(filter(str.isdigit, str(phone)))
    if len(digits) == 10:
        return "+91-" + digits
    if len(digits) == 12 and digits.startswith("91"):
        return "+91-" + digits[2:]
    return None

customers['phone'] = customers['phone'].apply(clean_phone)

# 4. Convert registration_date to YYYY-MM-DD
customers['registration_date'] = pd.to_datetime(
    customers['registration_date'],
    errors='coerce',
    dayfirst=True
).dt.strftime('%Y-%m-%d')

customers_after = len(customers)

print("\nCustomers before cleaning:", customers_before)
print("Customers after cleaning:", customers_after)

# -------- TRANSFORM PHASE : PRODUCTS --------

products_before = len(products)

# 1. Remove duplicate products
products = products.drop_duplicates(subset=['product_id'])

# 2. Fill missing prices with average price
products['price'] = pd.to_numeric(products['price'], errors='coerce')
avg_price = products['price'].mean()
products['price'] = products['price'].fillna(avg_price)

# 3. Standardize category names
products['category'] = products['category'].str.strip().str.capitalize()

# 4. Fill missing stock quantity with 0
products['stock_quantity'] = pd.to_numeric(products['stock_quantity'], errors='coerce').fillna(0).astype(int)

products_after = len(products)

print("\nProducts before cleaning:", products_before)
print("Products after cleaning:", products_after)

# -------- TRANSFORM PHASE : SALES --------

sales_before = len(sales)

# 1. Remove duplicate transactions
sales = sales.drop_duplicates(subset=['transaction_id'])

# 2. Remove rows with missing customer_id or product_id
sales = sales[sales['customer_id'].notna() & (sales['customer_id'] != "")]
sales = sales[sales['product_id'].notna() & (sales['product_id'] != "")]

# 3. Convert transaction_date to YYYY-MM-DD
sales['transaction_date'] = pd.to_datetime(
    sales['transaction_date'],
    errors='coerce',
    dayfirst=True
).dt.strftime('%Y-%m-%d')

# 4. Remove rows where date conversion failed
sales = sales[sales['transaction_date'].notna()]

# 5. Convert numeric columns
sales['quantity'] = pd.to_numeric(sales['quantity'], errors='coerce')
sales['unit_price'] = pd.to_numeric(sales['unit_price'], errors='coerce')

# 6. Create subtotal column
sales['subtotal'] = sales['quantity'] * sales['unit_price']

sales_after = len(sales)

print("\nSales before cleaning:", sales_before)
print("Sales after cleaning:", sales_after)

# -------- LOAD PHASE --------

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="MyPass@15",
    database="customer_db"
)

cursor = conn.cursor()

# -------- LOAD CUSTOMERS --------
for _, row in customers.iterrows():
    cursor.execute("""
        INSERT INTO customers 
        (first_name, last_name, email, phone, city, registration_date)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        to_sql_value(row['first_name']),
        to_sql_value(row['last_name']),
        to_sql_value(row['email']),
        to_sql_value(row['phone']),
        to_sql_value(row['city']),
        to_sql_value(row['registration_date'])
    ))


# -------- LOAD PRODUCTS --------
for _, row in products.iterrows():
    cursor.execute("""
        INSERT INTO products
        (product_name, category, price, stock_quantity)
        VALUES (%s, %s, %s, %s)
    """, (
        to_sql_value(row['product_name']),
        to_sql_value(row['category']),
        float(row['price']),
        int(row['stock_quantity'])
    ))

# -------- LOAD ORDERS & ORDER ITEMS --------

# Get one valid customer_id and product_id
cursor.execute("SELECT customer_id FROM customers LIMIT 1")
default_customer_id = cursor.fetchone()[0]

cursor.execute("SELECT product_id FROM products LIMIT 1")
default_product_id = cursor.fetchone()[0]

for _, row in sales.iterrows():

    # Insert order
    cursor.execute("""
        INSERT INTO orders (customer_id, order_date, total_amount)
        VALUES (%s, %s, %s)
    """, (
        default_customer_id,
        to_sql_value(row['transaction_date']),
        to_sql_value(row['subtotal'])
    ))

    order_id = cursor.lastrowid

    # Insert order item
    cursor.execute("""
        INSERT INTO order_items
        (order_id, product_id, quantity, unit_price, subtotal)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        order_id,
        default_product_id,
        int(row['quantity']),
        float(row['unit_price']),
        float(row['subtotal'])
    ))



conn.commit()
cursor.close()
conn.close()

print("Data successfully loaded into MySQL database")

