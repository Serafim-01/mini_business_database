from analyzer import (
    load_products,
    calculate_inventory_value,
    find_low_stock,
    find_most_expensive,
    find_cheapest,
    find_expensive_products,
    calculate_total_quantity,
    export_low_stock
)

def main():
    try:
        products = load_products("products.csv")
        
        if not products:
            print("No products found.")
            return

        total_value = calculate_inventory_value(products)
        low_stock = find_low_stock(products)
        expensive = find_most_expensive(products)
        cheapest = find_cheapest(products)
        expensive_products = find_expensive_products(products)
        total_qty = calculate_total_quantity(products)

        print("\nPRODUCT DATA ANALYZER")
        print("Total products:", len(products))
        print("Inventory value:", total_value)

        print("\nLOW STOCK PRODUCTS")
        for product in low_stock:
            print(product["name"], "Quantity:", product["quantity"])

        print("\nMOST EXPENSIVE PRODUCT")
        print(expensive["name"], expensive["price"])
        
        print("\nCHEAPEST PRODUCT")
        print(cheapest["name"], cheapest["price"])
        
        print("\nEXPENSIVE PRODUCTS (>100)")
        for p in expensive_products:
            print(p["name"], p["price"])
            
        print(f"\nTOTAL QUANTITY IN STOCK: {total_qty}")

        with open("report.txt", "w", encoding="utf-8") as file:
            file.write("PRODUCT ANALYSIS REPORT\n")
            file.write(f"Total products: {len(products)}\n")
            file.write(f"Inventory value: {total_value:.2f}\n")
            file.write(f"Total quantity: {total_qty}\n")
            file.write("\nLOW STOCK:\n")
            for product in low_stock:
                file.write(f"{product['name']}: {product['quantity']}\n")
                
        export_low_stock(low_stock, "low_stock.csv")

        print("\nReport and low_stock.csv saved successfully!")

    except (ValueError, KeyError, OSError) as error:
        print("Analysis error:", error)

if __name__ == "__main__":
    main()





