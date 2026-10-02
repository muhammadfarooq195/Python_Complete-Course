import tkinter as tk
from tkinter import ttk, messagebox


# =========================================================
# INVENTORY DATA
# =========================================================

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


# =========================================================
# COLORS
# =========================================================

BG_COLOR = "#F4F7FB"
SIDEBAR_COLOR = "#172033"
SIDEBAR_LIGHT = "#202B42"
PRIMARY = "#2563EB"
PRIMARY_DARK = "#1D4ED8"
SUCCESS = "#16A34A"
DANGER = "#DC2626"
WARNING = "#F59E0B"
TEXT_DARK = "#172033"
TEXT_GRAY = "#64748B"
WHITE = "#FFFFFF"
BORDER = "#E2E8F0"


# =========================================================
# MAIN WINDOW
# =========================================================

window = tk.Tk()

window.title("Inventory Management System")
window.geometry("1150x700")
window.minsize(1000, 650)
window.configure(bg=BG_COLOR)


# =========================================================
# STYLE
# =========================================================

style = ttk.Style()

style.theme_use("clam")


# Treeview style
style.configure(
    "Treeview",
    background=WHITE,
    foreground=TEXT_DARK,
    rowheight=42,
    fieldbackground=WHITE,
    font=("Segoe UI", 10),
    borderwidth=0
)

style.configure(
    "Treeview.Heading",
    background="#EEF2F7",
    foreground=TEXT_DARK,
    font=("Segoe UI", 10, "bold"),
    relief="flat"
)

style.map(
    "Treeview",
    background=[
        ("selected", "#DBEAFE")
    ],
    foreground=[
        ("selected", TEXT_DARK)
    ]
)


# =========================================================
# FUNCTIONS
# =========================================================

def get_inventory_value():

    total = 0

    for product in inventory:

        quantity = inventory[product]["quantity"]
        price = inventory[product]["price"]

        total += quantity * price

    return total


def get_low_stock_count():

    count = 0

    for product in inventory:

        if inventory[product]["quantity"] < inventory[product]["minimum"]:
            count += 1

    return count


def update_cards():

    total_products = len(inventory)

    low_stock = get_low_stock_count()

    total_value = get_inventory_value()

    products_value_label.config(
        text=str(total_products)
    )

    low_stock_value_label.config(
        text=str(low_stock)
    )

    inventory_value_label.config(
        text=f"Rs. {total_value:,}"
    )


def show_inventory():

    # Clear table
    for item in table.get_children():
        table.delete(item)

    search_text = search_entry.get().strip().lower()

    for product in inventory:

        # Search filter
        if search_text not in product.lower():
            continue

        quantity = inventory[product]["quantity"]
        minimum = inventory[product]["minimum"]
        unit = inventory[product]["unit"]
        price = inventory[product]["price"]

        if quantity < minimum:

            status = "LOW STOCK"
            tag = "low"

        else:

            status = "AVAILABLE"
            tag = "available"

        table.insert(
            "",
            tk.END,
            values=(
                product,
                quantity,
                minimum,
                unit,
                f"Rs. {price:,}",
                status
            ),
            tags=(tag,)
        )

    update_cards()


def search_inventory(event=None):

    show_inventory()


# =========================================================
# ADD STOCK
# =========================================================

def add_stock():

    popup = tk.Toplevel(window)

    popup.title("Add Stock")
    popup.geometry("420x300")
    popup.resizable(False, False)
    popup.configure(bg=WHITE)

    popup.transient(window)
    popup.grab_set()

    # Title
    tk.Label(
        popup,
        text="Add Stock",
        font=("Segoe UI", 20, "bold"),
        bg=WHITE,
        fg=TEXT_DARK
    ).pack(pady=(25, 20))

    # Product
    tk.Label(
        popup,
        text="Select Product",
        font=("Segoe UI", 10, "bold"),
        bg=WHITE,
        fg=TEXT_GRAY
    ).pack(anchor="w", padx=40)

    product_var = tk.StringVar()

    product_box = ttk.Combobox(
        popup,
        textvariable=product_var,
        values=list(inventory.keys()),
        state="readonly",
        font=("Segoe UI", 11)
    )

    product_box.pack(
        fill="x",
        padx=40,
        pady=(5, 15)
    )

    # Quantity
    tk.Label(
        popup,
        text="Quantity to Add",
        font=("Segoe UI", 10, "bold"),
        bg=WHITE,
        fg=TEXT_GRAY
    ).pack(anchor="w", padx=40)

    quantity_entry = tk.Entry(
        popup,
        font=("Segoe UI", 11),
        relief="solid",
        bd=1
    )

    quantity_entry.pack(
        fill="x",
        padx=40,
        pady=(5, 20)
    )

    def save_stock():

        product = product_var.get()

        if product == "":

            messagebox.showerror(
                "Error",
                "Please select a product.",
                parent=popup
            )

            return

        try:

            quantity = int(quantity_entry.get())

        except ValueError:

            messagebox.showerror(
                "Invalid Quantity",
                "Please enter a valid number.",
                parent=popup
            )

            return

        if quantity <= 0:

            messagebox.showerror(
                "Invalid Quantity",
                "Quantity must be greater than 0.",
                parent=popup
            )

            return

        inventory[product]["quantity"] += quantity

        show_inventory()

        messagebox.showinfo(
            "Success",
            f"{quantity} {inventory[product]['unit']} added to {product}.\n\n"
            f"New Quantity: {inventory[product]['quantity']}",
            parent=popup
        )

        popup.destroy()

    tk.Button(
        popup,
        text="Add Stock",
        command=save_stock,
        bg=PRIMARY,
        fg=WHITE,
        activebackground=PRIMARY_DARK,
        activeforeground=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        cursor="hand2",
        padx=20,
        pady=8
    ).pack()


# =========================================================
# REMOVE STOCK
# =========================================================

def remove_stock():

    popup = tk.Toplevel(window)

    popup.title("Remove Stock")
    popup.geometry("420x300")
    popup.resizable(False, False)
    popup.configure(bg=WHITE)

    popup.transient(window)
    popup.grab_set()

    tk.Label(
        popup,
        text="Remove Stock",
        font=("Segoe UI", 20, "bold"),
        bg=WHITE,
        fg=TEXT_DARK
    ).pack(pady=(25, 20))

    tk.Label(
        popup,
        text="Select Product",
        font=("Segoe UI", 10, "bold"),
        bg=WHITE,
        fg=TEXT_GRAY
    ).pack(anchor="w", padx=40)

    product_var = tk.StringVar()

    product_box = ttk.Combobox(
        popup,
        textvariable=product_var,
        values=list(inventory.keys()),
        state="readonly",
        font=("Segoe UI", 11)
    )

    product_box.pack(
        fill="x",
        padx=40,
        pady=(5, 15)
    )

    tk.Label(
        popup,
        text="Quantity to Remove",
        font=("Segoe UI", 10, "bold"),
        bg=WHITE,
        fg=TEXT_GRAY
    ).pack(anchor="w", padx=40)

    quantity_entry = tk.Entry(
        popup,
        font=("Segoe UI", 11),
        relief="solid",
        bd=1
    )

    quantity_entry.pack(
        fill="x",
        padx=40,
        pady=(5, 20)
    )

    def save_remove():

        product = product_var.get()

        if product == "":

            messagebox.showerror(
                "Error",
                "Please select a product.",
                parent=popup
            )

            return

        try:

            quantity = int(quantity_entry.get())

        except ValueError:

            messagebox.showerror(
                "Invalid Quantity",
                "Please enter a valid number.",
                parent=popup
            )

            return

        if quantity <= 0:

            messagebox.showerror(
                "Invalid Quantity",
                "Quantity must be greater than 0.",
                parent=popup
            )

            return

        if quantity > inventory[product]["quantity"]:

            messagebox.showerror(
                "Not Enough Stock",
                "Not enough stock available.",
                parent=popup
            )

            return

        inventory[product]["quantity"] -= quantity

        show_inventory()

        messagebox.showinfo(
            "Success",
            f"{quantity} {inventory[product]['unit']} removed from {product}.\n\n"
            f"New Quantity: {inventory[product]['quantity']}",
            parent=popup
        )

        popup.destroy()

    tk.Button(
        popup,
        text="Remove Stock",
        command=save_remove,
        bg=DANGER,
        fg=WHITE,
        activebackground="#B91C1C",
        activeforeground=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        cursor="hand2",
        padx=20,
        pady=8
    ).pack()


# =========================================================
# LOW STOCK
# =========================================================

def check_low_stock():

    low_products = []

    for product in inventory:

        quantity = inventory[product]["quantity"]
        minimum = inventory[product]["minimum"]

        if quantity < minimum:

            low_products.append(
                f"{product}   |   {quantity} {inventory[product]['unit']}"
            )

    if len(low_products) == 0:

        messagebox.showinfo(
            "Low Stock",
            "Great! There are no low-stock products."
        )

    else:

        messagebox.showwarning(
            "Low Stock Products",
            "The following products are low in stock:\n\n"
            + "\n".join(low_products)
        )


# =========================================================
# INVENTORY VALUE
# =========================================================

def show_inventory_value():

    total = get_inventory_value()

    messagebox.showinfo(
        "Inventory Value",
        f"Total Inventory Value\n\n"
        f"Rs. {total:,}"
    )


# =========================================================
# PURCHASE RECOMMENDATION
# =========================================================

def show_purchase_recommendation():

    popup = tk.Toplevel(window)

    popup.title("Purchase Recommendation")
    popup.geometry("750x550")
    popup.configure(bg=WHITE)

    popup.transient(window)
    popup.grab_set()

    tk.Label(
        popup,
        text="Purchase Recommendation",
        font=("Segoe UI", 20, "bold"),
        bg=WHITE,
        fg=TEXT_DARK
    ).pack(pady=20)

    columns = (
        "Product",
        "Current",
        "Target",
        "Purchase",
        "Cost"
    )

    recommendation_table = ttk.Treeview(
        popup,
        columns=columns,
        show="headings",
        height=15
    )

    for column in columns:

        recommendation_table.heading(
            column,
            text=column
        )

    recommendation_table.column(
        "Product",
        width=160
    )

    recommendation_table.column(
        "Current",
        width=100
    )

    recommendation_table.column(
        "Target",
        width=100
    )

    recommendation_table.column(
        "Purchase",
        width=120
    )

    recommendation_table.column(
        "Cost",
        width=130
    )

    recommendation_table.pack(
        padx=25,
        pady=10
    )

    total_cost = 0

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

        total_cost += estimated_cost

        recommendation_table.insert(
            "",
            tk.END,
            values=(
                product,
                current_stock,
                target_stock,
                recommended_purchase,
                f"Rs. {estimated_cost:,}"
            )
        )

    tk.Label(
        popup,
        text=f"Total Estimated Purchase Cost: Rs. {total_cost:,}",
        font=("Segoe UI", 14, "bold"),
        bg=WHITE,
        fg=PRIMARY
    ).pack(pady=15)

    tk.Button(
        popup,
        text="Close",
        command=popup.destroy,
        bg=SIDEBAR_COLOR,
        fg=WHITE,
        activebackground=SIDEBAR_LIGHT,
        activeforeground=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        cursor="hand2",
        padx=30,
        pady=8
    ).pack()


# =========================================================
# EXIT
# =========================================================

def exit_system():

    answer = messagebox.askyesno(
        "Exit",
        "Are you sure you want to exit?"
    )

    if answer:

        window.destroy()


# =========================================================
# SIDEBAR
# =========================================================

sidebar = tk.Frame(
    window,
    bg=SIDEBAR_COLOR,
    width=230
)

sidebar.pack(
    side="left",
    fill="y"
)

sidebar.pack_propagate(False)


# Logo / App Name

tk.Label(
    sidebar,
    text="INVENTORY",
    font=("Segoe UI", 20, "bold"),
    bg=SIDEBAR_COLOR,
    fg=WHITE
).pack(pady=(35, 0))

tk.Label(
    sidebar,
    text="MANAGEMENT",
    font=("Segoe UI", 10),
    bg=SIDEBAR_COLOR,
    fg="#94A3B8"
).pack(pady=(0, 35))


# Sidebar buttons

def sidebar_button(text, command):

    button = tk.Button(
        sidebar,
        text=text,
        command=command,
        anchor="w",
        bg=SIDEBAR_COLOR,
        fg="#CBD5E1",
        activebackground=SIDEBAR_LIGHT,
        activeforeground=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=25,
        pady=13
    )

    button.pack(
        fill="x",
        padx=10,
        pady=2
    )

    return button


sidebar_button(
    "   Dashboard",
    show_inventory
)

sidebar_button(
    "   Inventory",
    show_inventory
)

sidebar_button(
    "   Low Stock",
    check_low_stock
)

sidebar_button(
    "   Add Stock",
    add_stock
)

sidebar_button(
    "   Remove Stock",
    remove_stock
)

sidebar_button(
    "   Purchase Plan",
    show_purchase_recommendation
)


# Exit at bottom

tk.Frame(
    sidebar,
    bg=SIDEBAR_COLOR
).pack(
    expand=True
)

sidebar_button(
    "   Exit Application",
    exit_system
)


# =========================================================
# MAIN AREA
# =========================================================

main_area = tk.Frame(
    window,
    bg=BG_COLOR
)

main_area.pack(
    side="left",
    fill="both",
    expand=True
)


# =========================================================
# HEADER
# =========================================================

header = tk.Frame(
    main_area,
    bg=BG_COLOR
)

header.pack(
    fill="x",
    padx=35,
    pady=(30, 10)
)


tk.Label(
    header,
    text="Dashboard",
    font=("Segoe UI", 26, "bold"),
    bg=BG_COLOR,
    fg=TEXT_DARK
).pack(side="left")


tk.Label(
    header,
    text="Inventory overview and stock management",
    font=("Segoe UI", 10),
    bg=BG_COLOR,
    fg=TEXT_GRAY
).pack(
    side="left",
    padx=20,
    pady=(10, 0)
)


# =========================================================
# CARDS
# =========================================================

cards_frame = tk.Frame(
    main_area,
    bg=BG_COLOR
)

cards_frame.pack(
    fill="x",
    padx=35,
    pady=15
)


def create_card(parent, title_text, value_text):

    card = tk.Frame(
        parent,
        bg=WHITE,
        highlightbackground=BORDER,
        highlightthickness=1
    )

    card.pack(
        side="left",
        fill="both",
        expand=True,
        padx=6
    )

    tk.Label(
        card,
        text=title_text,
        font=("Segoe UI", 10),
        bg=WHITE,
        fg=TEXT_GRAY
    ).pack(
        anchor="w",
        padx=20,
        pady=(18, 3)
    )

    value_label = tk.Label(
        card,
        text=value_text,
        font=("Segoe UI", 20, "bold"),
        bg=WHITE,
        fg=TEXT_DARK
    )

    value_label.pack(
        anchor="w",
        padx=20,
        pady=(0, 18)
    )

    return value_label


products_value_label = create_card(
    cards_frame,
    "TOTAL PRODUCTS",
    "0"
)

low_stock_value_label = create_card(
    cards_frame,
    "LOW STOCK",
    "0"
)

inventory_value_label = create_card(
    cards_frame,
    "INVENTORY VALUE",
    "Rs. 0"
)


# =========================================================
# INVENTORY SECTION
# =========================================================

section = tk.Frame(
    main_area,
    bg=WHITE,
    highlightbackground=BORDER,
    highlightthickness=1
)

section.pack(
    fill="both",
    expand=True,
    padx=35,
    pady=(10, 25)
)


# Section header

section_header = tk.Frame(
    section,
    bg=WHITE
)

section_header.pack(
    fill="x",
    padx=20,
    pady=15
)


tk.Label(
    section_header,
    text="Inventory",
    font=("Segoe UI", 16, "bold"),
    bg=WHITE,
    fg=TEXT_DARK
).pack(side="left")


# Search

search_entry = tk.Entry(
    section_header,
    font=("Segoe UI", 10),
    relief="solid",
    bd=1,
    width=28
)

search_entry.pack(
    side="right",
    padx=(10, 0),
    ipady=7
)

search_entry.insert(
    0,
    ""
)

search_entry.bind(
    "<KeyRelease>",
    search_inventory
)


tk.Label(
    section_header,
    text="Search:",
    font=("Segoe UI", 10),
    bg=WHITE,
    fg=TEXT_GRAY
).pack(
    side="right"
)


# =========================================================
# TABLE
# =========================================================

table_frame = tk.Frame(
    section,
    bg=WHITE
)

table_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=(0, 20)
)


columns = (
    "Product",
    "Quantity",
    "Minimum",
    "Unit",
    "Price",
    "Status"
)

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)


table.heading(
    "Product",
    text="PRODUCT"
)

table.heading(
    "Quantity",
    text="QUANTITY"
)

table.heading(
    "Minimum",
    text="MINIMUM"
)

table.heading(
    "Unit",
    text="UNIT"
)

table.heading(
    "Price",
    text="PRICE"
)

table.heading(
    "Status",
    text="STATUS"
)


table.column(
    "Product",
    width=180,
    anchor="w"
)

table.column(
    "Quantity",
    width=100,
    anchor="center"
)

table.column(
    "Minimum",
    width=100,
    anchor="center"
)

table.column(
    "Unit",
    width=100,
    anchor="center"
)

table.column(
    "Price",
    width=120,
    anchor="center"
)

table.column(
    "Status",
    width=130,
    anchor="center"
)


# Status colors

table.tag_configure(
    "low",
    foreground=DANGER
)

table.tag_configure(
    "available",
    foreground=SUCCESS
)


# Scrollbar

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=table.yview
)

table.configure(
    yscrollcommand=scrollbar.set
)


table.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.pack(
    side="right",
    fill="y"
)


# =========================================================
# START
# =========================================================

show_inventory()

window.mainloop()