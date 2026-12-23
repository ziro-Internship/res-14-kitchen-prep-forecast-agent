"""Generate synthetic restaurant data for the Kitchen Prep Forecast Agent."""

import json
import random
from pathlib import Path
from datetime import date, timedelta
from faker import Faker

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

random.seed(42)

fake = Faker("en_IN")
Faker.seed(42)
DISHES = [
    {"dish_id": "D001", "dish_name": "Chicken Biryani", "station": "Biryani Station", "selling_price_inr": 180, "is_available": True},
    {"dish_id": "D002", "dish_name": "Paneer Biryani", "station": "Biryani Station", "selling_price_inr": 160, "is_available": True},
    {"dish_id": "D003", "dish_name": "Veg Fried Rice", "station": "Main Course", "selling_price_inr": 120, "is_available": True},
    {"dish_id": "D004", "dish_name": "Chicken 65", "station": "Starter Station", "selling_price_inr": 150, "is_available": True},
    {"dish_id": "D005", "dish_name": "Paneer Butter Masala", "station": "Curry Station", "selling_price_inr": 190, "is_available": True},
]

INGREDIENTS = [
    {"ingredient_id": "I001", "ingredient_name": "Basmati Rice", "unit": "kg"},
    {"ingredient_id": "I002", "ingredient_name": "Chicken", "unit": "kg"},
    {"ingredient_id": "I003", "ingredient_name": "Paneer", "unit": "kg"},
    {"ingredient_id": "I004", "ingredient_name": "Cooking Oil", "unit": "litre"},
    {"ingredient_id": "I005", "ingredient_name": "Onion", "unit": "kg"},
    {"ingredient_id": "I006", "ingredient_name": "Tomato", "unit": "kg"},
]

RECIPES = [
    {"recipe_id": "R001", "dish_id": "D001", "ingredient_id": "I001", "quantity_per_portion": 0.15, "unit": "kg"},
    {"recipe_id": "R002", "dish_id": "D001", "ingredient_id": "I002", "quantity_per_portion": 0.12, "unit": "kg"},
    {"recipe_id": "R003", "dish_id": "D001", "ingredient_id": "I004", "quantity_per_portion": 0.02, "unit": "litre"},
    {"recipe_id": "R004", "dish_id": "D002", "ingredient_id": "I001", "quantity_per_portion": 0.15, "unit": "kg"},
    {"recipe_id": "R005", "dish_id": "D002", "ingredient_id": "I003", "quantity_per_portion": 0.10, "unit": "kg"},
    {"recipe_id": "R006", "dish_id": "D003", "ingredient_id": "I001", "quantity_per_portion": 0.12, "unit": "kg"},
    {"recipe_id": "R007", "dish_id": "D003", "ingredient_id": "I004", "quantity_per_portion": 0.02, "unit": "litre"},
    {"recipe_id": "R008", "dish_id": "D004", "ingredient_id": "I002", "quantity_per_portion": 0.15, "unit": "kg"},
    {"recipe_id": "R009", "dish_id": "D004", "ingredient_id": "I004", "quantity_per_portion": 0.03, "unit": "litre"},
    {"recipe_id": "R010", "dish_id": "D005", "ingredient_id": "I003", "quantity_per_portion": 0.12, "unit": "kg"},
    {"recipe_id": "R011", "dish_id": "D005", "ingredient_id": "I006", "quantity_per_portion": 0.08, "unit": "kg"},
]

INVENTORY = [
    {"inventory_id": "INV001", "ingredient_id": "I001", "available_quantity": 20, "unit": "kg"},
    {"inventory_id": "INV002", "ingredient_id": "I002", "available_quantity": 8, "unit": "kg"},
    {"inventory_id": "INV003", "ingredient_id": "I003", "available_quantity": 5, "unit": "kg"},
    {"inventory_id": "INV004", "ingredient_id": "I004", "available_quantity": 15, "unit": "litre"},
    {"inventory_id": "INV005", "ingredient_id": "I005", "available_quantity": 10, "unit": "kg"},
    {"inventory_id": "INV006", "ingredient_id": "I006", "available_quantity": 6, "unit": "kg"},
]


def generate_sales(days=90):
    sales = []
    today = date.today()

    for day_offset in range(days):
        sale_date = today - timedelta(days=days - day_offset - 1)

        for dish in DISHES:
            quantity = random.randint(10, 55)

            # Add a small weekend demand increase.
            if sale_date.weekday() >= 5:
                quantity = int(quantity * 1.2)

            sales.append({
                "sale_id": f"S{len(sales) + 1:05d}",
                "sale_date": sale_date.isoformat(),
                "dish_id": dish["dish_id"],
                "quantity_sold": quantity,
            })

    return sales


def save_json(filename, records):
    path = DATA_DIR / filename
    path.write_text(
        json.dumps(records, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"Created {filename}: {len(records)} records")


def main():
    DATA_DIR.mkdir(exist_ok=True)

    datasets = {
        "dishes.json": DISHES,
        "sales.json": generate_sales(),
        "ingredients.json": INGREDIENTS,
        "recipes.json": RECIPES,
        "inventory.json": INVENTORY,
    }

    for filename, records in datasets.items():
        save_json(filename, records)

    print("\nRestaurant synthetic datasets generated successfully!")


if __name__ == "__main__":
    main()