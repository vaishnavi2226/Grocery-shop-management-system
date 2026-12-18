
from collections import deque
import time

# =====================================
# DATA STRUCTURES
# =====================================

products = {}
product_codes = set()
orders = deque()
history = []
categories = {"Grocery": {}}


# =====================================
# 1. ADD PRODUCT
# =====================================

def add_product():
    print("\n--- ADD PRODUCT ---")

    code = input("Enter product code: ").strip().upper()
    name = input("Enter product name: ").strip()
    category = input("Enter category: ").strip()

    if not code or not name or not category:
        print("Error: Fields cannot be empty!")
        return

    if code in product_codes:
        print("Error: Product code already exists!")
        return

    try:
        quantity = int(input("Enter stock quantity: "))

        if quantity < 0:
            print("Error: Quantity cannot be negative!")
            return

    except ValueError:
        print("Error: Enter a valid number!")
        return

    products[code] = {
        "name": name,
        "quantity": quantity,
        "category": category
    }

    product_codes.add(code)

    if category not in categories["Grocery"]:
        categories["Grocery"][category] = []

    categories["Grocery"][category].append(code)

    print("Product added successfully!")


# =====================================
# 2. DISPLAY PRODUCTS
# =====================================

def display_products():
    print("\n--- PRODUCT LIST ---")

    if not products:
        print("No products available. Please add products first.")
        return

    print("-" * 55)
    print("CODE       NAME          QUANTITY       CATEGORY")
    print("-" * 55)

    for code, details in products.items():
        print(
            f"{code:<10} "
            f"{details['name']:<14} "
            f"{details['quantity']:<14} "
            f"{details['category']}"
        )

    print("-" * 55)


# =====================================
# 3. SEARCH PRODUCT
# =====================================

def search_product():
    print("\n--- SEARCH PRODUCT ---")

    if not products:
        print("No products available to search!")
        return

    code = input("Enter product code: ").strip().upper()

    if code in products:
        product = products[code]

        print("\nProduct Found!")
        print("Code:", code)
        print("Name:", product["name"])
        print("Quantity:", product["quantity"])
        print("Category:", product["category"])

        history.append(code)

    else:
        print("Product not found!")


# =====================================
# 4. ADD ORDER
# =====================================

def add_order():
    print("\n--- ADD ORDER ---")

    if not products:
        print("No products available. Add products first!")
        return

    code = input("Enter product code: ").strip().upper()

    if code not in products:
        print("Product not found!")
        return

    try:
        quantity = int(input("Enter order quantity: "))

        if quantity <= 0:
            print("Order quantity must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid integer!")
        return

    if quantity > products[code]["quantity"]:
        print("Insufficient stock!")
        return

    order = {
        "code": code,
        "quantity": quantity
    }

    orders.append(order)

    print("Order added successfully!")
    print("Total pending orders:", len(orders))


# =====================================
# 5. PROCESS ORDER
# =====================================

def process_order():
    print("\n--- PROCESS ORDER ---")

    if not orders:
        print("No pending orders available!")
        return

    order = orders.popleft()

    code = order["code"]
    quantity = order["quantity"]

    if products[code]["quantity"] >= quantity:

        products[code]["quantity"] -= quantity

        print("\nOrder processed successfully!")
        print("Product:", products[code]["name"])
        print("Quantity:", quantity)
        print("Remaining stock:", products[code]["quantity"])

    else:
        print("\nOrder could not be fulfilled!")
        print("Insufficient stock at processing time.")

    print("Pending orders:", len(orders))


# =====================================
# 6. VIEW PENDING ORDERS
# =====================================

def view_orders():
    print("\n--- PENDING ORDERS ---")

    if not orders:
        print("No pending orders!")
        return

    for i, order in enumerate(orders, start=1):

        code = order["code"]
        quantity = order["quantity"]

        print(
            f"Order {i}: "
            f"{products[code]['name']} - {quantity} units"
        )

    print("Total pending orders:", len(orders))


# =====================================
# 7. VIEW SEARCH HISTORY
# =====================================

def view_history():
    print("\n--- SEARCH HISTORY ---")

    if not history:
        print("Search history is empty!")
        return

    for code in reversed(history):
        print(code, "-", products[code]["name"])


# =====================================
# 8. PREVIOUS PRODUCT
# =====================================

def previous_product():
    print("\n--- PREVIOUS PRODUCT ---")

    if len(history) < 2:
        print("No previous product available!")
        return

    # Remove current product from history
    history.pop()

    # Get previous product
    code = history[-1]

    print("Previous Product:")
    print("Code:", code)
    print("Name:", products[code]["name"])


# =====================================
# 9. SINGLY LINKED LIST
# =====================================

class Node:
    def __init__(self, code):
        self.code = code
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, code):
        new_node = Node(code)

        if self.head is None:
            self.head = new_node
            self.tail = new_node

        else:
            self.tail.next = new_node
            self.tail = new_node

    def display(self):
        current = self.head

        print("HEAD", end="")

        while current is not None:
            name = products[current.code]["name"]

            print(" ->", name, end="")

            current = current.next

        print(" -> None")


def display_linked_list():
    print("\n--- SINGLY LINKED LIST ---")

    if not products:
        print("No products available!")
        return

    linked_list = LinkedList()

    for code in products:
        linked_list.append(code)

    linked_list.display()


# =====================================
# 10. DISPLAY CATEGORY TREE
# =====================================

def display_categories():
    print("\n--- PRODUCT CATEGORY TREE ---")

    if not categories["Grocery"]:
        print("No categories available!")
        return

    print("Grocery")

    for category, codes in categories["Grocery"].items():

        print("  |--", category)

        for code in codes:
            print("      |--", products[code]["name"])


# =====================================
# 11. PERFORMANCE TEST
# =====================================

def performance_test():
    print("\n--- PERFORMANCE TEST ---")

    sizes = [100, 1000, 10000]
    searches = 1000

    for size in sizes:

        dummy_products = {}

        # Create test products
        for i in range(size):
            code = "P" + str(i).zfill(5)
            dummy_products[code] = "Product" + str(i)

        target = "P" + str(size - 1).zfill(5)

        # Dictionary lookup
        start = time.perf_counter()

        for i in range(searches):
            dummy_products.get(target)

        dictionary_time = (
            time.perf_counter() - start
        ) / searches

        # Linear search
        start = time.perf_counter()

        for i in range(searches):
            for code in dummy_products:
                if code == target:
                    break

        linear_time = (
            time.perf_counter() - start
        ) / searches

        print("\nRecords:", size)
        print("Target:", target)

        print(
            "Dictionary average:",
            dictionary_time,
            "seconds"
        )

        print(
            "Linear search average:",
            linear_time,
            "seconds"
        )


# =====================================
# 12. MAIN MENU
# =====================================

while True:

    print("\n========== GROCERY SHOP SYSTEM ==========")
    print("1. Add Product")
    print("2. Display Products")
    print("3. Search Product")
    print("4. Add Order")
    print("5. Process Order")
    print("6. Pending Orders")
    print("7. View Search History")
    print("8. Previous Product")
    print("9. Display Linked List")
    print("10. Display Categories")
    print("11. Performance Test")
    print("12. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        add_product()

    elif choice == "2":
        display_products()

    elif choice == "3":
        search_product()

    elif choice == "4":
        add_order()

    elif choice == "5":
        process_order()

    elif choice == "6":
        view_orders()

    elif choice == "7":
        view_history()

    elif choice == "8":
        previous_product()

    elif choice == "9":
        display_linked_list()

    elif choice == "10":
        display_categories()

    elif choice == "11":
        performance_test()

    elif choice == "12":
        print("\nThank you for using Grocery Shop System!")
        break

    else:
        print("Invalid choice! Please enter 1 to 12.")
