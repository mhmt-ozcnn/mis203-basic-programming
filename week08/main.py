from cafe import CATEGORIES, MenuItem, Order
from storage import MENU_FILE, ORDERS_FILE, REPORT_FILE, append_order, load_menu, load_orders, save_menu, write_report


def handle_order(menu):
    customer = input("Customer name: ").strip()
    if not customer:
        print("Customer name cannot be empty.")
        return

    order_id = len(load_orders()) + 1
    order = Order(order_id, customer)

    while True: #its works when customer write down "done" then executed
        raw_code = input("Item code (or done): ").strip()
        if raw_code.lower() == "done":
            break

        code = raw_code.upper()
        if code not in menu:
            print("Unknown code.")
            continue

        item = menu[code]
        qty_raw = input("Quantity: ").strip()
        #checks its should be a number
        try:
            qty = int(qty_raw)
        except ValueError:
            print("Enter a whole number.")
            continue
        #checks quantities causes
        if qty < 1:
            print("Quantity must be at least 1.")
            continue
        if qty > item.stock:
            print(f"Not enough stock. Available: {item.stock}")
            continue

        if order.add(item, qty):
            print(f"Added: {qty} x {item.name}")

    if not order.lines:
        print("Order cancelled (no items).")
        return

    print(order.receipt())
    append_order(order)
    save_menu(menu)


def handle_history(): #its shows customer's total order.
    orders = load_orders()
    if not orders:
        print("No orders yet.")
        return
    for order_id, customer, items, total in orders:
        total_items = sum(items.values())
        print(f"{order_id} | {customer} | {total_items} items | {total:.2f} TRY")


def handle_report(menu): #its pretend report on the screen
    orders = load_orders()
    order_count = len(orders)
    total_revenue = sum(total for _, _, _, total in orders)
    avg_order = (total_revenue / order_count) if order_count > 0 else 0.0

    item_quantities = {}
    category_quantities = {cat: 0 for cat in CATEGORIES}

    for _, _, items, _ in orders:
        for code, qty in items.items():
            item_quantities[code] = item_quantities.get(code, 0) + qty
            if code in menu:
                cat = menu[code].category
                category_quantities[cat] = category_quantities.get(cat, 0) + qty

    if item_quantities:
        best_code, best_qty = max(item_quantities.items(), key=lambda pair: pair[1])
        best_name = menu[best_code].name if best_code in menu else best_code
        best_seller_text = f"Best seller: {best_name} ({best_qty})"
    else:
        best_seller_text = "Best seller: none"

    low_stock_items = [
        f"{item.name} ({item.stock})"
        for item in menu.values()
        if item.stock < 5
    ]
    low_stock_text = ", ".join(low_stock_items) if low_stock_items else "none"

    lines = [
        f"Orders: {order_count}",
        f"Revenue: {total_revenue:.2f} TRY",
        f"Average order: {avg_order:.2f} TRY",
        best_seller_text,
        "Items sold by category:",
    ]
    for cat in CATEGORIES:
        lines.append(f"  {cat}: {category_quantities.get(cat, 0)}")
    lines.append(f"Low stock: {low_stock_text}")

    for line in lines:
        print(line)

    write_report(lines)
    print("Report saved to data/report.txt")


def main(): #its create a menu options for customers.
    if not MENU_FILE.exists(): #its check is there menu file
        print("data/menu.txt not found. Create it first.")
        return
    menu = load_menu()
    print(f"Campus Cafe Order Desk - {len(menu)} items loaded") 

    while True:
        cmd = input("menu / order / history / report / quit: ").strip().lower() 

        if cmd == "menu":
            for item in menu.values():
                print(item)
        elif cmd == "order":
            handle_order(menu)
        elif cmd == "history":
            handle_history()
        elif cmd == "report":
            handle_report(menu)
        elif cmd == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")

# Run main() only when this script is executed directly
if __name__ == "__main__":
    main()
