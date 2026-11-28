def main():
    products = get_data() # get product info
    instock = list(filter(lambda product: product["in_stock"], products)) # filter out out of stock items into a new list
    discount = list(map(lambda product: {**product, "discounted_price": round(product["price"] * 0.9, 2)}, products)) # apply a discount to all products and add them to a new list
    electronics = [product for product in products if product["price"] <= 200 and product["category"] == "electronics"] # grabs all electronics below $200 and adds them to a new list
    ordered = sorted(products, key=lambda product: product["price"]) # sorts products by price and adds them to a new list
    total = sum(product["price"] for product in instock) # adds all prices of instock items into an float
    categories = {product["category"] for product in products} # gets all categories and adds them to a dict
    grouped = {category: [product for product in products if product["category"] == category] for category in categories} # groups all products by category and adds them to a dict
    
    # display data
    preview_results("Products", products)
    preview_results("Instock", instock)
    preview_results("Discount", discount)
    preview_results("Electronics", electronics)
    preview_results("Ordered", ordered)
    preview_results("Total Instock Value", total)
    show_grouped_summary(grouped)

def get_data():
    """Returns a list of dicts
    """    
    products = [
    {"name": "Laptop", "price": 999.99, "category": "electronics", "in_stock": True},
    {"name": "Python Book", "price": 39.99, "category": "books", "in_stock": True},
    {"name": "Headphones", "price": 149.99, "category": "electronics", "in_stock": False},
    {"name": "Desk Lamp", "price": 29.99, "category": "home", "in_stock": True},
    {"name": "AI Textbook", "price": 89.99, "category": "books", "in_stock": True},
    {"name": "Monitor", "price": 349.99, "category": "electronics", "in_stock": True},
    {"name": "Notebook", "price": 4.99, "category": "office", "in_stock": True},
    {"name": "Keyboard", "price": 79.99, "category": "electronics", "in_stock": False},
]
    return products

def preview_results(label, payload):
    """Formats and displays various types of data

    Args:
        label (str): what the payload represents
        payload (list,float): data to be formatted
    """    
    if isinstance(payload, list):
        print(f"--- {label} ({len(payload)}) ---")
        for item in payload:
            extra = f" | discounted: ${item['discounted_price']}" if "discounted_price" in item else ""
            print(f"  - {item['name']}: ${item['price']}{extra}")
    else:
        print(f"--- {label} ---")
        print(f"  -${payload}")
    

def show_grouped_summary(mapping):
    """formats and displays a list of dicts

    Args:
        mapping (dict): data containing product info ordered by category
    """    
    for group_name, entries in mapping.items():
        print(f"=== {group_name} ({len(entries)}) ===")
        for entry in entries:
            print(f"  - {entry['name']}: ${entry['price']}")


if __name__ == "__main__":
    main()