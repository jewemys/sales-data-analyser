def load_sales(filename):

    try:
        with open(filename, "r") as file:
            file.readline() # This is to skip the top csv line that defines the order/structure of our csv data
            sales_list = [] # Best if we keep the list to be created ONCE the file successfully opens
            skipped = 0


            for line in file:
                try:
                    sales_info = {
                        "name": None,
                        "product": None,
                        "category": None,
                        "price": None,
                        "quantity": None
                    }

                    info = line.strip().split(",")
                    i = 0
                    for key in sales_info.keys():
                        sales_info[key] = info[i]
                        i += 1

                    sales_info["price"] = int(sales_info["price"])
                    sales_info["quantity"] = int(sales_info["quantity"])
            
                    sales_list.append(sales_info)

                except ValueError as e:
                    print(f"Skipped row: {line.strip()}")
                    print(f"{e}\n")
                    skipped += 1

    except FileNotFoundError:
        return f"File not found: {filename}"
    
    print(f"Loaded {len(sales_list)} records.")
    print(f"Skipped {skipped} records.")

    return sales_list


def calculate_total_sales(sales):
    if not sales:
        return 0

    total_revenue = 0

    for item in sales:
        total_revenue += item["price"] * item["quantity"]

    return f"Total Revenue:\n{total_revenue}"


def top_product(sales):
    if not sales:
        return None

    top_item = None

    for item in sales:

        products = {
        "product": None,
        "revenue": None,
        }
        
        products["product"] = item["product"]
        products["revenue"] = item["price"] * item["quantity"]


        if not top_item:
            top_item = products
            continue
        
        if products["revenue"] > top_item["revenue"]:
            top_item = products

    return top_item


def sales_by_category(sales):
    if not sales:
        return None

    categories = {}

    for item in sales:
        if item["category"] not in categories:
            categories[item["category"]] = item["price"] * item["quantity"]
        else:
            categories[item["category"]] += item["price"] * item["quantity"]


    return categories


def cusotmer_spending(sales):
    if not sales:
        return None
    
    customers = {}

    for item in sales:
        if item["name"] not in customers:
            customers[item["name"]] = item["price"] * item["quantity"]
        else:
            customers[item["name"]] += item["price"] * item["quantity"]
    
    return customers


def generate_report(sales):
    if not sales:
        return "No data provided."

    total_revenue = calculate_total_sales(sales)
    top_item = top_product(sales)

    sales_category = sales_by_category(sales)

    customers_spent = cusotmer_spending(sales)



    with open("report.txt", "w") as file:
        file.write("SALES REPORT\n")
        file.write("============\n")
        file.write("\n")
        file.write(total_revenue)
        file.write("\n")
        file.write(f"\nTop Product:\n{top_item["product"]} (${str(top_item["revenue"])})")
        file.write("\n")
        file.write(f"\nSales By Category:\n")

        for key, value in sales_category.items():
            file.write(f"{key}: ${str(value)}\n")

        file.write("\n")
        file.write(f"Customer Spending:\n")

        for key, value in customers_spent.items():
            file.write(f"{key}: ${str(value)}\n")