class InventoryDesk:
    def __init__(self):
        self.inventory = {
            "P01": {"name": "Notebook", "price": 50.0, "stock": 20},
            "P02": {"name": "Pen", "price": 15.0, "stock": 45},
            "P03": {"name": "Eraser", "price": 10.0, "stock": 30}
        }

    def show_stock(self):
        code = input("Enter product code: ").strip().upper()
        if code in self.inventory:
            item = self.inventory[code]
            print(f"{code} - {item['name']}: {item['stock']} in stock (Price: {item['price']})")
        else:
            print("Product not found.")

    def sell_item(self):
        code = input("Enter product code: ").strip().upper()
        if code in self.inventory:
            qty = int(input("Enter quantity to sell: "))
            if qty <= 0:
                print("Quantity must be greater than 0.")
            elif qty <= self.inventory[code]["stock"]:
                self.inventory[code]["stock"] -= qty
                total = qty * self.inventory[code]["price"]
                print(f"Sold {qty} {self.inventory[code]['name']}(s). Total: {total}")
            else:
                print(f"Not enough stock! Available: {self.inventory[code]['stock']}")
        else:
            print("Product not found.")

    def restock_item(self):
        code = input("Enter product code: ").strip().upper()
        if code in self.inventory:
            qty = int(input("Enter quantity to add: "))
            if qty > 0:
                self.inventory[code]["stock"] += qty
                print(f"Restocked {self.inventory[code]['name']}. New stock: {self.inventory[code]['stock']}")
            else:
                print("Quantity must be greater than 0.")
        else:
            print("Product not found.")

    def print_report(self):
        print("\n--- INVENTORY REPORT ---")
        total_items = 0
        total_value = 0.0
        for code, info in self.inventory.items():
            item_value = info["price"] * info["stock"]
            total_items += info["stock"]
            total_value += item_value
            print(f"{code} | {info['name']} | Price: {info['price']} | Stock: {info['stock']} | Value: {item_value}")
        print(f"Total Stock Units: {total_items}")
        print(f"Total Inventory Value: {total_value}")


desk = InventoryDesk()

while True:
    print("\nCommands: stock | sell | restock | report | exit")
    command = input("Enter command: ").strip().lower()

    if command == "stock":
        desk.show_stock()
    elif command == "sell":
        desk.sell_item()
    elif command == "restock":
        desk.restock_item()
    elif command == "report":
        desk.print_report()
    elif command == "exit":
        print("Exiting Inventory Desk.")
        break
    else:
        print("Invalid command. Please try again.")