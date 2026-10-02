inventory = {
    "Milk": {
        "quantity": 8,
        "minimum": 10,
        "unit": "Liter",
        "price": 250
    },
    "Rice": {
        "quantity": 25,
        "minimum": 10,
        "unit": "Kg",
        "price": 300
    },
    "Sugar": {
        "quantity": 5,
        "minimum": 10,
        "unit": "Kg",
        "price": 180
    },
    "Cooking Oil": {
        "quantity": 15,
        "minimum": 8,
        "unit": "Liter",
        "price": 550
    },
    "Tea": {
       "quantity": 4,
        "minimum": 10,
        "unit": "Pack",
        "price": 250
    }} 

def show_inventory():
    print("========== INVENTORY ==========")


    for products in inventory:
        print(products)
        print("Quantity:", inventory[products]["quantity"])
        print("Unit:", inventory[products]["unit"])
        print("Price:", inventory[products]["price"])
        print()

def check_low_stock():
    print("========== LOW STOCK ==========")

    for products in inventory:

        if inventory[products]["quantity"] < inventory[products]["minimum"]:
            print(products, "is LOW STOCK")
            print("Quantity:", inventory[products]["quantity"])
            print("Minimum Stock:", inventory[products]["minimum"])
            print("Unit:", inventory[products]["unit"])
            print()

def add_stock():
    print("============ ADD STOCK ==========")

    product = (input("Enter product name: "))

    if product in inventory:
        print("Product found")
        try:
            quantity = int(input("Enter quantity to add: "))

            if quantity <= 0:
                print("Negative value not accepted")

            else:
                print("Quantity is valid")

                inventory[product]["quantity"] = inventory[product]["quantity"] + quantity
                print("Stock added successfully")
                print("New quantity:", inventory[product]["quantity"])
        except ValueError:
            print("Please enter a valid number")

    else:
        print("Product Not Found")


def remove_stock():
    print("============ REMOVE STOCK ==========")

    product = input("Enter product name: ")

    if product in inventory:
        print("Product found")
        try:
            quantity = int(input("Enter quantity to remove: "))

            if quantity <= 0:
                print("Negative value not accepted")

            elif quantity > inventory[product]["quantity"]:
                print("Not enough stock available")

            else:
                inventory[product]["quantity"] = inventory[product]["quantity"] - quantity

                print("Stock removed successfully")
                print("New quantity:", inventory[product]["quantity"])
        except ValueError:
            print("Please enter a valid number")        

    else:
        print("Product Not Found")


def show_inventory_value():
    print("============ INVENTORY VALUE ==========")

    total = 0

    for product in inventory:
        quantity = inventory[product]["quantity"]
        price = inventory[product]["price"]

        value = quantity * price

        total = total + value

    print("Total Inventory Value:", total)

def show_purchase_recommendation():
    print("============ PURCHASE RECOMMENDATION ==========")

    total_purchase_cost = 0
    for product in inventory:
        current_stock= inventory[product]["quantity"]
        minimum_stock= inventory[product]["minimum"]
        price = inventory[product]["price"]
        target_stock = minimum_stock * 2

        if current_stock < target_stock:
            recommended_purchase= target_stock - current_stock
        else:
            recommended_purchase = 0

        estimated_cost = recommended_purchase*price
        total_purchase_cost += estimated_cost

        print(product)
        print("CURRENT STOCK:", current_stock)
        print("RECOMMENDED_PURCHASE:", recommended_purchase)
        print("ESTIMATED COST: Rs.", estimated_cost)
        print()
    print("TOTAL ESTIMATED PURCHASE COST: Rs.", total_purchase_cost)

def save_inventory():
    with open("inventory_report.txt", "w") as f:

        for product in inventory:
            f.write("Product: " + product + "\n")
            f.write("Quantity: " + str(inventory[product]["quantity"]) + "\n")
            f.write("Unit: " + inventory[product]["unit"] + "\n")
            f.write("Price: " + str(inventory[product]["price"]) + "\n")
            f.write("------------------------\n")


while True:
    print("===== INVENTORY SYSTEM =====")
    print("1. View Inventory")
    print("2. Check Low Stock")
    print("3. Add Stock")
    print("4. Remove Stock")
    print("5. Inventory Value")
    print("6. Purchase Recommendation")
    print("7. Save Inventory Report")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        show_inventory()

    elif choice == "2":
        check_low_stock()

    elif choice == "3":
        add_stock()

    elif choice == "4":
        remove_stock()

    elif choice == "5":
        show_inventory_value()

    elif choice == "6":
        show_purchase_recommendation()

    elif choice == "7":
        save_inventory()
        print("Inventory report saved.")

    elif choice == "8":
        print("Exiting Inventory System...")
        break

    else:
        print("Invalid choice. Please try again.")

