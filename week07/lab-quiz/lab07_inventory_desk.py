#Creating Products Dictionary 
products = {
    "P101": {"name": "Notebook", "price": 45.0, "stock": 20},
    "P102": {"name": "Pen", "price": 12.5, "stock": 35},
    "P103": {"name": "Folder", "price": 28.0, "stock": 15},
}

#Creating infinite loop with WHILE TRUE and user can do anything with this code structure.

while True:
    print("\nInventory Desk")
    print("1. Show stock")
    print("2. Sell items")
    print("3. Restock items")
    print("4. Print report")
    print("5. Exit")
    command = input("Choose a command: ").strip()
    #Checking command and showing user Stock.
    if command == "1":
        print("\nStock")
        for code, product in products.items():
            print(f"{code} - {product['name']}: {product['stock']} in stock")
    #Checking command and shows which product user want to sell and calculating product total price and. Also if product can not find in the inventory it print product code not found.
    elif command == "2":
        code = input("Product code: ").strip().upper()
        if code not in products:
            print("Product code not found.")
        else:
            quantity_text = input("Quantity to sell: ").strip()
            if not quantity_text.isdigit():
                print("Enter a whole-number quantity.")
            else:
                quantity = int(quantity_text)
                if quantity <= 0:
                    print("Quantity must be greater than zero.")
                elif quantity > products[code]["stock"]:
                    print("Not enough stock available.")
                else:
                    products[code]["stock"] -= quantity
                    total = quantity * products[code]["price"]
                    print(f"Sold {quantity} {products[code]['name']}(s). Total: {total:.2f}")
    #Adding new stock any product.
    elif command == "3":
        code = input("Product code: ").strip().upper()
        if code not in products:
            print("Product code not found.")
        else:
            quantity_text = input("Quantity to add: ").strip()
            if not quantity_text.isdigit():
                print("Enter a whole-number quantity.")
            else:
                quantity = int(quantity_text)
                if quantity <= 0:
                    print("Quantity must be greater than zero.")
                else:
                    products[code]["stock"] += quantity
                    print(f"Added {quantity} {products[code]['name']}(s).")
    #Calculating total inventory value.
    elif command == "4":
        print("\nInventory Report")
        inventory_value = 0
        for code, product in products.items():
            value = product["price"] * product["stock"]
            inventory_value += value
            print(f"{code} - {product['name']}: price {product['price']:.2f}, "
                      f"stock {product['stock']}, value {value:.2f}")
        print(f"Total inventory value: {inventory_value:.2f}")
    elif command == "5":
        print("Goodbye.")
        break
    else:
            print("Choose a number from 1 to 5.")


