# import database
# from order import *

# while True:

#     print("\n====== ZOMATO ORDERING SYSTEM ======")
#     print("1. Place Order")
#     print("2. View Orders")
#     print("3. Search Order")
#     print("4. Update Quantity")
#     print("5. Delete Order")
#     print("6. Exit")

#     choice = int(input("Enter Choice: "))

#     if choice == 1:
        
#         customer = input("Customer Name: ")
#         restaurant = input("Restaurant Name: ")
#         food = input("Food Name: ")

#         quantity = int(input("Quantity: "))
#         price = float(input("Price Per Item: "))

#         add_order(customer, restaurant, food, quantity, price)

#     elif choice == 2:
#         show_orders()
#         break

#     elif choice == 3:
#         oid = int(input("Enter Order ID: "))
#         search_order(oid)

#     elif choice == 4:
#         oid = int(input("Enter Order ID: "))
#         quantity = int(input("Enter New Quantity: "))
#         update_quantity(oid, quantity)

#     elif choice == 5:
#         oid = int(input("Enter Order ID: "))
#         delete_order(oid)

#     elif choice == 6:
#         print("Thank You for Using Zomato Ordering System")
#         break

#     else:
#         print("Invalid Choice")



import database
from order import (
    add_order,
    show_orders,
    search_order,
    update_quantity,
    delete_order
)


while True:

    print("\n====== ZOMATO ORDERING SYSTEM ======")
    print("1. Place Order")
    print("2. View Orders")
    print("3. Search Order")
    print("4. Update Quantity")
    print("5. Delete Order")
    print("6. Exit")

    try:
        choice = int(input("Enter Choice: "))

        if choice == 1:

            customer = input("Customer Name: ")
            restaurant = input("Restaurant Name: ")
            food = input("Food Name: ")

            quantity = int(input("Quantity: "))
            price = float(input("Price Per Item: "))

            add_order(
                customer,
                restaurant,
                food,
                quantity,
                price
            )

        elif choice == 2:

            show_orders()

        elif choice == 3:

            oid = int(input("Enter Order ID: "))
            search_order(oid)

        elif choice == 4:

            oid = int(input("Enter Order ID: "))
            quantity = int(input("Enter New Quantity: "))

            update_quantity(oid, quantity)

        elif choice == 5:

            oid = int(input("Enter Order ID: "))
            delete_order(oid)

        elif choice == 6:

            print("\nThank You for Using Zomato Ordering System!")
            break

        else:

            print("\nInvalid Choice. Please try again.")

    except ValueError:

        print("\nPlease enter a valid number.")