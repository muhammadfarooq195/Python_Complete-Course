import tkinter as tk
from tkinter import ttk, messagebox, simpledialog


# =========================
# INVENTORY DATA
# =========================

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
    }
}


# =========================
# MAIN WINDOW
# =========================

window = tk.Tk()

window.title("Inventory Management System")
window.geometry("900x600")
window.resizable(False, False)


# =========================
# TITLE
# =========================

title = tk.Label(
    window,
    text="INVENTORY MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold")
)

title.pack(pady=20)


# =========================
# INVENTORY TABLE
# =========================

columns = (
    "Product",
    "Quantity",
    "Minimum",
    "Unit",
    "Price",
    "Status"
)

table = ttk.Treeview(
    window,
    columns=columns,
    show="headings",
    height=12
)


for column in columns:
    table.heading(column, text=column)


table.column("Product", width=150)
table.column("Quantity", width=100)
table.column("Minimum", width=100)
table.column("Unit", width=100)
table.column("Price", width=100)
table.column("Status", width=120)


table.pack(pady=10)


# =========================
# SHOW INVENTORY
# =========================

def show_inventory():

    # Purani table clear karo
    for item in table.get_children():
        table.delete(item)

    # Inventory ko table mein show karo
    for product in inventory:

        quantity = inventory[product]["quantity"]
        minimum = inventory[product]["minimum"]
        unit = inventory[product]["unit"]
        price = inventory[product]["price"]

        if quantity < minimum:
            status = "LOW STOCK"
        else:
            status = "Available"

        table.insert(
            "",
            tk.END,
            values=(
                product,
                quantity,
                minimum,
                unit,
                price,
                status
            )
        )


# =========================
# CHECK LOW STOCK
# =========================

def check_low_stock():

    low_stock_products = []

    for product in inventory:

        quantity = inventory[product]["quantity"]
        minimum = inventory[product]["minimum"]

        if quantity < minimum:
            low_stock_products.append(
                f"{product} - Quantity: {quantity}"
            )

    if len(low_stock_products) == 0:

        messagebox.showinfo(
            "Low Stock",
            "No product is currently low in stock."
        )

    else:

        messagebox.showwarning(
            "Low Stock",
            "Low Stock Products:\n\n" +
            "\n".join(low_stock_products)
        )

    show_inventory()


# =========================
# ADD STOCK
# =========================

def add_stock():

    product = simpledialog.askstring(
        "Add Stock",
        "Enter product name:"
    )

    if product is None:
        return

    if product in inventory:

        quantity = simpledialog.askinteger(
            "Add Stock",
            "Enter quantity to add:"
        )

        if quantity is None:
            return

        if quantity <= 0:

            messagebox.showerror(
                "Invalid Quantity",
                "Please enter a positive number."
            )

        else:

            inventory[product]["quantity"] += quantity

            messagebox.showinfo(
                "Success",
                f"Stock added successfully.\n\n"
                f"Product: {product}\n"
                f"New Quantity: {inventory[product]['quantity']}"
            )

            show_inventory()

    else:

        messagebox.showerror(
            "Product Not Found",
            f"{product} was not found in inventory."
        )


# =========================
# REMOVE STOCK
# =========================

def remove_stock():

    product = simpledialog.askstring(
        "Remove Stock",
        "Enter product name:"
    )

    if product is None:
        return

    if product in inventory:

        quantity = simpledialog.askinteger(
            "Remove Stock",
            "Enter quantity to remove:"
        )

        if quantity is None:
            return

        if quantity <= 0:

            messagebox.showerror(
                "Invalid Quantity",
                "Please enter a positive number."
            )

        elif quantity > inventory[product]["quantity"]:

            messagebox.showerror(
                "Not Enough Stock",
                "Not enough stock available."
            )

        else:

            inventory[product]["quantity"] -= quantity

            messagebox.showinfo(
                "Success",
                f"Stock removed successfully.\n\n"
                f"Product: {product}\n"
                f"New Quantity: {inventory[product]['quantity']}"
            )

            show_inventory()

    else:

        messagebox.showerror(
            "Product Not Found",
            f"{product} was not found in inventory."
        )


# =========================
# INVENTORY VALUE
# =========================

def show_inventory_value():

    total = 0

    for product in inventory:

        quantity = inventory[product]["quantity"]
        price = inventory[product]["price"]

        value = quantity * price

        total += value

    messagebox.showinfo(
        "Inventory Value",
        f"Total Inventory Value:\n\nRs. {total}"
    )


# =========================
# PURCHASE RECOMMENDATION
# =========================

def show_purchase_recommendation():

    total_purchase_cost = 0

    recommendation_text = ""

    for product in inventory:

        current_stock = inventory[product]["quantity"]
        minimum_stock = inventory[product]["minimum"]
        price = inventory[product]["price"]

        target_stock = minimum_stock * 2

        if current_stock < target_stock:

            recommended_purchase = (
                target_stock - current_stock
            )

        else:

            recommended_purchase = 0

        estimated_cost = (
            recommended_purchase * price
        )

        total_purchase_cost += estimated_cost

        recommendation_text += (
            f"Product: {product}\n"
            f"Current Stock: {current_stock}\n"
            f"Recommended Purchase: "
            f"{recommended_purchase}\n"
            f"Estimated Cost: Rs. {estimated_cost}\n"
            f"{'-' * 40}\n"
        )

    recommendation_text += (
        f"\nTOTAL ESTIMATED PURCHASE COST: "
        f"Rs. {total_purchase_cost}"
    )

    messagebox.showinfo(
        "Purchase Recommendation",
        recommendation_text
    )


# =========================
# EXIT
# =========================

def exit_system():

    answer = messagebox.askyesno(
        "Exit",
        "Are you sure you want to exit?"
    )

    if answer:
        window.destroy()


# =========================
# BUTTON FRAME
# =========================

button_frame = tk.Frame(window)

button_frame.pack(pady=15)


# =========================
# BUTTONS
# =========================

view_button = tk.Button(
    button_frame,
    text="View Inventory",
    width=20,
    command=show_inventory
)

view_button.grid(row=0, column=0, padx=5, pady=5)


low_stock_button = tk.Button(
    button_frame,
    text="Check Low Stock",
    width=20,
    command=check_low_stock
)

low_stock_button.grid(row=0, column=1, padx=5, pady=5)


add_button = tk.Button(
    button_frame,
    text="Add Stock",
    width=20,
    command=add_stock
)

add_button.grid(row=1, column=0, padx=5, pady=5)


remove_button = tk.Button(
    button_frame,
    text="Remove Stock",
    width=20,
    command=remove_stock
)

remove_button.grid(row=1, column=1, padx=5, pady=5)


value_button = tk.Button(
    button_frame,
    text="Inventory Value",
    width=20,
    command=show_inventory_value
)

value_button.grid(row=2, column=0, padx=5, pady=5)


purchase_button = tk.Button(
    button_frame,
    text="Purchase Recommendation",
    width=20,
    command=show_purchase_recommendation
)

purchase_button.grid(row=2, column=1, padx=5, pady=5)


exit_button = tk.Button(
    button_frame,
    text="Exit",
    width=20,
    command=exit_system
)

exit_button.grid(row=3, column=0, columnspan=2, pady=10)


# =========================
# STARTING INVENTORY
# =========================

show_inventory()


# =========================
# START PROGRAM
# =========================

window.mainloop()