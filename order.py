import sqlite3


def connect():
    return sqlite3.connect("zomato.db")


# Add Order
def add_order(name, restaurant, food, quantity, price):
    conn = connect()
    cursor = conn.cursor()

    total = quantity * price

    cursor.execute("""
    INSERT INTO orders
    (customer_name, restaurant_name, food_name, quantity, price, total_bill)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, restaurant, food, quantity, price, total))

    conn.commit()
    conn.close()

    print("\nOrder Placed Successfully!")
    print("Total Bill =", total)


# View Orders
def show_orders():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM orders")
    data = cursor.fetchall()

    if len(data) == 0:
        print("\nNo Orders Found")
    else:
        print("\n----- ALL ORDERS -----")
        for row in data:
            print(row)

    conn.close()


# Search Order
def search_order(order_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM orders WHERE order_id=?",
        (order_id,)
    )

    data = cursor.fetchone()

    if data:
        print("\nOrder Found")
        print(data)
    else:
        print("\nOrder Not Found")

    conn.close()


# Update Quantity
def update_quantity(order_id, quantity):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT price FROM orders WHERE order_id=?",
        (order_id,)
    )

    result = cursor.fetchone()

    if result:
        price = result[0]
        total = price * quantity

        cursor.execute("""
        UPDATE orders
        SET quantity=?,
            total_bill=?
        WHERE order_id=?
        """, (quantity, total, order_id))

        conn.commit()
        print("\nOrder Updated Successfully")

    else:
        print("\nOrder Not Found")

    conn.close()


# Delete Order
def delete_order(order_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM orders WHERE order_id=?",
        (order_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        print("\nOrder Deleted Successfully")
    else:
        print("\nOrder Not Found")

    conn.close()