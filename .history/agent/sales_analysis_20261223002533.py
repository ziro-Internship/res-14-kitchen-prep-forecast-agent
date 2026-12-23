
from collections import defaultdict
from statistics import mean


def analyze_sales(sales_data):
    dish_sales = defaultdict(list)

    for record in sales_data:
        dish_name = record.get("dish_name")

        quantity = record.get(
            "quantity_sold",
            record.get("quantity", 0)
        )

        if dish_name and quantity is not None:
            dish_sales[dish_name].append(float(quantity))

    results = []

    for dish, quantities in dish_sales.items():
        results.append({
            "dish_name": dish,
            "total_sold": sum(quantities),
            "average_demand": round(mean(quantities), 2),
            "sales_records": len(quantities)
        })

    return results


if __name__ == "__main__":
    sample_sales = [
        {"dish_name": "Chicken Biryani", "quantity_sold": 30},
        {"dish_name": "Chicken Biryani", "quantity_sold": 40},
        {"dish_name": "Veg Biryani", "quantity_sold": 20},
        {"dish_name": "Veg Biryani", "quantity_sold": 25}
    ]

    print(analyze_sales(sample_sales))
