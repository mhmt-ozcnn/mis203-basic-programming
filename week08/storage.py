from datetime import datetime
from pathlib import Path
from cafe import CATEGORIES, MenuItem

#Resolve the "data" directory relative to this script's location so paths work regardless of cwd
DATA = Path(__file__).resolve().parent / "data"
#Data file paths inside the project's data directory
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"

def load_menu(filepath: Path = MENU_FILE):
    menu = {}

    if not filepath.exists(): #it checks menu file is there
        print(f"File not Found: {filepath}")
        return menu
    
    with filepath.open("r", encoding="utf-8") as f: #its reads menu file and check causes
        for line_no, raw_line in enumerate(f, start=1):
            line = raw_line.strip()
            if not line:
                continue
            parts = line.split("|")
            if len(parts) != 5:
                print(f"Skipped line {line_no}: {line}")
                continue

            code_raw, name, category, price_str, stock_str = parts
            code = code_raw.strip().upper()
            name = name.strip()
            category = category.strip()

            if category not in CATEGORIES:
                print(f"Skipped line {line_no}: {line}")
                continue
            try:
                price = float(price_str.strip())
                stock = int(stock_str.strip())
            except ValueError:
                print(f"Skipped line {line_no}: {line}")
                continue

            menu[code] = MenuItem(code, name, category, price, stock)

    return menu

def save_menu(menu, filepath: Path = MENU_FILE): #its check is there menu file and also rewrite stocks in the file.
    filepath.parent.mkdir(parents=True, exist_ok=True)
    items = menu.values() if isinstance(menu, dict) else menu

    with filepath.open("w", encoding="utf-8") as f:
        for item in items:
            f.writelines(item.to_line() + "\n")

def append_order(order, filepath: Path = ORDERS_FILE): #its check is there order file and also write orders in the file.
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with filepath.open("a", encoding="utf-8") as f:
        f.write(order.to_line() + "\n")

#Load saved orders from file and return a list of tuples
def load_orders(filepath: Path = ORDERS_FILE):
    if not filepath.exists():
        return []
    orders = []

    with filepath.open("r", encoding="utf-8") as f: #its read order file with utf-8 read mode
        for raw_line in f:
            line = raw_line.strip()
            if not line:
                continue

            parts = line.split("|") #expected format in the file
            if len(parts) != 4:
                continue

            order_id_str, customer, items_str, total_str = parts

            try:
                order_id = int(order_id_str.strip())
            except ValueError:
                order_id = order_id_str.strip()
            customer = customer.strip()
            items = {}

            if items_str.strip(): #split pairs and sum quantities per item code in the dictionary
                for pair in items_str.split(","):
                    if ":" not in pair:
                        continue
                    code, qty_str = pair.split(":", 1)
                    code = code.strip().upper()
                    qty = int(qty_str.strip())
                    items[code] = items.get(code, 0) + qty
            total = float(total_str.strip())
            orders.append((order_id, customer, items, total))

    return orders

def write_report(lines, filepath: Path = REPORT_FILE):
    filepath.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S") 
    with filepath.open("a", encoding="utf-8") as f: #i used here "a" because i want to hold past reports date.
        f.write(f"--- Report Generated: {timestamp} ---\n") #it adds a timestamp each report.
        for line in lines:
            text = str(line)
            if not text.endswith("\n"):
                text += "\n"
            f.writelines(text)
        f.write("\n")