
"""Generate synthetic restaurant data for the Kitchen Prep Forecast Agent.

Uses:
- Python Faker for synthetic Indian customer and order data.
- Python random for reproducible sales and inventory data.
- Optional Groq LLM for synthetic restaurant scenarios.

No real customer data is used.
"""

import json
import os
import random
import urllib.request
import urllib.error

from pathlib import Path
from datetime import date, timedelta
from faker import Faker


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

random.seed(42)

fake = Faker("en_IN")
Faker.seed(42)


# --------------------------------------------------
# RESTAURANT MENU DATA
# --------------------------------------------------

DISHES = [
    {"dish_id": "D001", "dish_name": "Chicken Biryani", "station": "Biryani Station", "selling_price_inr": 180, "is_available": True},
    {"dish_id": "D002", "dish_name": "Paneer Biryani", "station": "Biryani Station", "selling_price_inr": 160, "is_available": True},
    {"dish_id": "D003", "dish_name": "Veg Fried Rice", "station": "Main Course", "selling_price_inr": 120, "is_available": True},
    {"dish_id": "D004", "dish_name": "Chicken 65", "station": "Starter Station", "selling_price_inr": 150, "is_available": True},
    {"dish_id": "D005", "dish_name": "Paneer Butter Masala", "station": "Curry Station", "selling_price_inr": 190, "is_available": True},
]


# --------------------------------------------------
# INGREDIENT DATA
# --------------------------------------------------

INGREDIENTS = [
    {"ingredient_id": "I001", "ingredient_name": "Basmati Rice", "unit": "kg"},
    {"ingredient_id": "I002", "ingredient_name": "Chicken", "unit": "kg"},
    {"ingredient_id": "I003", "ingredient_name": "Paneer", "unit": "kg"},
    {"ingredient_id": "I004", "ingredient_name": "Cooking Oil", "unit": "litre"},
    {"ingredient_id": "I005", "ingredient_name": "Onion", "unit": "kg"},
    {"ingredient_id": "I006", "ingredient_name": "Tomato", "unit": "kg"},
]


# --------------------------------------------------
# RECIPE DATA
# --------------------------------------------------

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


# --------------------------------------------------
# INVENTORY DATA
# --------------------------------------------------

INVENTORY = [
    {"inventory_id": "INV001", "ingredient_id": "I001", "available_quantity": 20.0, "unit": "kg"},
    {"inventory_id": "INV002", "ingredient_id": "I002", "available_quantity": 8.0, "unit": "kg"},
    {"inventory_id": "INV003", "ingredient_id": "I003", "available_quantity": 5.0, "unit": "kg"},
    {"inventory_id": "INV004", "ingredient_id": "I004", "available_quantity": 15.0, "unit": "litre"},
    {"inventory_id": "INV005", "ingredient_id": "I005", "available_quantity": 10.0, "unit": "kg"},
    {"inventory_id": "INV006", "ingredient_id": "I006", "available_quantity": 6.0, "unit": "kg"},
]


# --------------------------------------------------
# GENERATE HISTORICAL SALES
# --------------------------------------------------

def generate_sales(days=90):
    sales = []
    today = date.today()

    for day_offset in range(days):
        sale_date = today - timedelta(days=days - day_offset - 1)

        for dish in DISHES:
            quantity = random.randint(10, 55)

            if sale_date.weekday() >= 5:
                quantity = int(quantity * 1.2)

            sales.append({
                "sale_id": f"S{len(sales) + 1:05d}",
                "sale_date": sale_date.isoformat(),
                "dish_id": dish["dish_id"],
                "quantity_sold": quantity,
            })

    return sales


# --------------------------------------------------
# GENERATE FAKER CUSTOMER ORDERS
# --------------------------------------------------

def generate_orders(count=100):
    orders = []

    for index in range(count):
        dish = random.choice(DISHES)
        quantity = random.randint(1, 5)
        unit_price = dish["selling_price_inr"]

        order_date = date.today() - timedelta(
            days=random.randint(0, 29)
        )

        orders.append({
            "order_id": f"ORD{index + 1:05d}",
            "order_date": order_date.isoformat(),
            "customer_name": fake.name(),
            "city": fake.city(),
            "dish_id": dish["dish_id"],
            "dish_name": dish["dish_name"],
            "quantity": quantity,
            "unit_price_inr": unit_price,
            "total_amount_inr": quantity * unit_price,
            "payment_method": random.choice(
                ["UPI", "Cash", "Card"]
            ),
        })

    return orders


# --------------------------------------------------
# OPTIONAL LLM SYNTHETIC SCENARIOS
# --------------------------------------------------

def generate_llm_scenarios():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print(
            "\nGROQ_API_KEY not found. "
            "Skipping LLM scenario generation."
        )
        return []

    prompt = """
Generate exactly 5 fictional restaurant kitchen scenarios
for an Indian restaurant.

Return ONLY a valid JSON array.

Each object must contain:
- scenario_id
- scenario
- expected_action

Use Indian restaurant context, INR currency where relevant,
and realistic kitchen situations.

All scenarios must be fictional.
Do not include real people's personal information.
"""

    payload = {
        "model": os.getenv(
            "LLM_MODEL", "llama-3.3-70b-versatile"
        ),
        "messages": [
            {
                "role": "system",
                "content": (
                    "You generate fictional synthetic restaurant "
                    "data. Return valid JSON only."
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        "temperature": 0.4,
    }

    request = urllib.request.Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        content = result["choices"][0]["message"]["content"]

        # Extract JSON if the model wraps it in Markdown.
        content = content.strip()
        if content.startswith("```"):
            content = content.split("\n", 1)[1]
            content = content.rsplit("```", 1)[0].strip()

        scenarios = json.loads(content)

        if not isinstance(scenarios, list):
            raise ValueError("LLM response is not a JSON array")

        print(f"LLM generated {len(scenarios)} scenarios.")
        return scenarios

    except urllib.error.HTTPError as error:
    print(f"Groq HTTP Error: {error.code}")
    print("Reason:", error.reason)
    print("Details:", error.read().decode("utf-8"))
    return []

   except (urllib.error.URLError, TimeoutError, KeyError,
        ValueError, json.JSONDecodeError) as error:
    print(f"LLM generation failed: {urllib.error.error}")
    return []


# --------------------------------------------------
# SAVE JSON FILES
# --------------------------------------------------

def save_json(filename, records):
    path = DATA_DIR / filename

    path.write_text(
        json.dumps(
            records,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8",
    )

    print(f"Created {filename}: {len(records)} records")


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    datasets = {
        "dishes.json": DISHES,
        "sales.json": generate_sales(),
        "ingredients.json": INGREDIENTS,
        "recipes.json": RECIPES,
        "inventory.json": INVENTORY,
        "orders.json": generate_orders(),
    }

    # Save Faker and existing project datasets.
    for filename, records in datasets.items():
        save_json(filename, records)

    # Generate optional LLM scenarios.
    scenarios = generate_llm_scenarios()

    if scenarios:
        save_json("llm_scenarios.json", scenarios)

    print("\nSynthetic restaurant datasets generated successfully!")
    print("All customer names and order records are fictional.")


if __name__ == "__main__":
    main()
