import csv

def load_products(filename):
    products = []
    with open(filename, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                price = float(row["price"])
                quantity = int(row["quantity"])
            except ValueError:
                raise ValueError(f"Ошибка в строке: {row['name']}. Цена или количество не являются числами!")

            product = {
                "name": row["name"].strip(),
                "price": price,
                "quantity": quantity
            }
            
            if not product["name"]:
                raise ValueError("Пустое имя товара")
            if product["price"] <= 0:
                raise ValueError("Неверная цена")
            if product["quantity"] < 0:
                raise ValueError("Неверное количество")
                
            products.append(product)
    return products

def calculate_inventory_value(products):
    total = 0
    for product in products:
        total += (product["price"] * product["quantity"])
    return total

def find_low_stock(products, limit=10):
    result = []
    for product in products:
        if product["quantity"] < limit:
            result.append(product)
    return result

def find_most_expensive(products):
    if not products:
        return None
    return max(products, key=lambda product: product["price"])

def find_cheapest(products):
    if not products:
        return None
    return min(products, key=lambda product: product["price"])

def find_expensive_products(products):
    result = []
    for product in products:
        if product["price"] > 100:
            result.append(product)
    return result

def calculate_total_quantity(products):
    total = 0
    for product in products:
        total += product["quantity"]
    return total

def export_low_stock(low_stock_products, filename="low_stock.csv"):
    with open(filename, "w", encoding="utf-8", newline="") as file:
        fieldnames = ["name", "price", "quantity"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(low_stock_products)


