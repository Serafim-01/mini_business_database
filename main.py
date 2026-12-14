from database import (
    create_tables,
    add_product,
    add_customer,
    add_order,
    add_category,
    get_products_with_categories
)

def main():
    create_tables()

    add_category("Электроника")
    add_category("Аксессуары")

    add_product("Laptop", 850, 5, 1)
    add_product("Monitor", 200, 7, 1)
    add_product("Mouse", 25, 30, 2)
    add_product("Keyboard", 50, 12, 2)

    add_customer("Alex Smith", "alex@example.com")
    add_order(1, 875)

    print("=== ТОВАРЫ И ИХ КАТЕГОРИИ ===")
    for item in get_products_with_categories():
        print(item)

if __name__ == "__main__":
    main()