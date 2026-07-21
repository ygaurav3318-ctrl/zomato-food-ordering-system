import sqlite3

conn = sqlite3.connect("zomato.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders(
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT ,
    restaurant_name TEXT ,
    food_name TEXT ,
    quantity INTEGER ,
    price REAL ,
    total_bill REAL 
             )
         """)
conn.commit()
print("table create")
print("database create done")