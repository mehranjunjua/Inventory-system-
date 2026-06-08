class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, name, quantity):
        if name in self.items:
            self.items[name] += quantity
        else:
            self.items[name] = quantity
        print(f"Added {quantity} {name}(s)")

    def remove_item(self, name, quantity):
        if name in self.items:
            if self.items[name] >= quantity:
                self.items[name] -= quantity
                print(f"Removed {quantity} {name}(s)")
            else:
                print("Not enough stock!")
        else:
            print("Item not found!")

    def view_inventory(self):
        print("\n--- Inventory ---")
        if not self.items:
            print("No items available")
        else:
            for item, qty in self.items.items():
                print(f"{item}: {qty}")


inventory = Inventory()

while True:
    print("\n1. Add Item")
    print("2. Remove Item")
    print("3. View Inventory")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        name = input("Enter item name: ")
        qty = int(input("Enter quantity: "))
        inventory.add_item(name, qty)

    elif choice == "2":
        name = input("Enter item name: ")
        qty = int(input("Enter quantity: "))
        inventory.remove_item(name, qty)

    elif choice == "3":
        inventory.view_inventory()

    elif choice == "4":
        print("Exiting system...")
        break

    else:
        print("Invalid choice!")