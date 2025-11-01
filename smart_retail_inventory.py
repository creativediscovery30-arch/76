"""
Smart Retail Inventory Application
----------------------------------
A simple Python program to manage retail products, sales, and reports.

Features:
1. Add new products to inventory
2. View all available products
3. Record a sale and update stock
4. Generate total sales summary

Developed for: ICT711 - Advanced Software Engineering (Assignment 2)
"""

import json
from datetime import datetime
import os


# ----------------------------- Utility Functions ----------------------------- #

def load_data(filename):
    """Load data from JSON file; if missing, return empty list."""
    if not os.path.exists(filename):
        return []
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_data(filename, data):
    """Save Python list data as formatted JSON."""
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def validate_positive_number(prompt):
    """Ensure user enters a positive number (price or quantity)."""
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a positive value.")
            else:
                return value
        except ValueError:
            print("Invalid input! Enter a valid number.")


# ----------------------------- Main Application ------------------------------ #

class SmartRetailInventory:
    def __init__(self):
        """Initialize inventory and sales storage files."""
        self.products_file = "products.json"
        self.sales_file = "sales.json"
        self.products = load_data(self.products_file)
        self.sales = load_data(self.sales_file)

    # ------------------- Inventory Management ------------------- #
    def add_product(self):
        """Add a new product to the inventory."""
        pid = input("Enter Product ID: ").strip()
        name = input("Enter Product Name: ").strip()
        price = validate_positive_number("Enter Price ($): ")
        quantity = validate_positive_number("Enter Quantity: ")

        # Check for duplicate ID
        for product in self.products:
            if product["pid"] == pid:
                print("Product ID already exists! Try again.")
                return

        new_product = {
            "pid": pid,
            "name": name,
            "price": price,
            "quantity": quantity
        }

        self.products.append(new_product)
        save_data(self.products_file, self.products)
        print(f"Product '{name}' added successfully!")

    def view_inventory(self):
        """Display all available products."""
        if not self.products:
            print("No products found in inventory.")
            return
        print("\n--- Current Inventory ---")
        for p in self.products:
            print(f"{p['pid']} | {p['name']} | ${p['price']:.2f} | Qty: {p['quantity']}")

    # ------------------- Sales Management ------------------- #
    def record_sale(self):
        """Record a sale transaction and update stock."""
        if not self.products:
            print("Inventory is empty! Add products first.")
            return

        pid = input("Enter Product ID to sell: ").strip()
        quantity = int(validate_positive_number("Enter Quantity Sold: "))

        for product in self.products:
            if product["pid"] == pid:
                if product["quantity"] >= quantity:
                    total = quantity * product["price"]
                    product["quantity"] -= quantity
                    sale = {
                        "product_id": pid,
                        "name": product["name"],
                        "quantity": quantity,
                        "total": total,
                        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    self.sales.append(sale)

                    # Save updates
                    save_data(self.products_file, self.products)
                    save_data(self.sales_file, self.sales)
                    print(f"Sale recorded successfully! Total: ${total:.2f}")
                    return
                else:
                    print("Insufficient stock!")
                    return
        print("Product not found!")

    # ------------------- Reporting ------------------- #
    def view_sales_report(self):
        """Display a summary of total sales and transactions."""
        if not self.sales:
            print("No sales recorded yet.")
            return

        total_revenue = sum(s["total"] for s in self.sales)
        print("\n--- SALES SUMMARY REPORT ---")
        print(f"Total Transactions: {len(self.sales)}")
        print(f"Total Revenue: ${total_revenue:.2f}")
        print(f"Last Update: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # ------------------- Menu ------------------- #
    def run(self):
        """Run the interactive menu loop."""
        while True:
            print("\n=== SMART RETAIL INVENTORY SYSTEM ===")
            print("1. Add Product")
            print("2. View Inventory")
            print("3. Record Sale")
            print("4. View Sales Report")
            print("5. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_product()
            elif choice == "2":
                self.view_inventory()
            elif choice == "3":
                self.record_sale()
            elif choice == "4":
                self.view_sales_report()
            elif choice == "5":
                print("Exiting system... Goodbye!")
                break
            else:
                print("Invalid choice! Please try again.")


# ----------------------------- Run Application ------------------------------- #

if __name__ == "__main__":
    app = SmartRetailInventory()
    app.run()
