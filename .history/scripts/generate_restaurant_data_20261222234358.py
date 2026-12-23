
"""Generate synthetic data for the RES-14 Kitchen Prep Forecast Agent."""

import json
import os
import random
import urllib.request
import urllib.error
from pathlib import Path
from datetime import date, timedelta

from faker import Faker

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

fake = Faker("en_IN")
Faker.seed(42)
random.seed(42)

# -------------------- DISHES --------------------

DISHES = [
    {"dish_id": "D001", "dish_name": "Chicken Biryani", "station": "Biryani Station", "selling_price_inr": 180, "is_available": True},
    {"dish_id": "D002", "dish_name": "Paneer Biryani", "station": "Biryani Station", "selling_price_inr": 160, "is_available": True},
    {"dish_id": "D003", "dish_name": "Veg Fried Rice", "station": "Main Course", "selling_price_inr": 120, "is_available": True},
    {"dish_id": "D004", "dish_name": "Chicken 65", "station": "Starter Station", "selling_price_inr": 150, "is_available": True},
    {"dish_id": "D005", "dish_name": "Paneer Butter Masala", "station": "Curry Station", "selling_price_inr": 190, "is_available": True},
]

# -------------------- INGREDIENTS --------------------

INGREDIENTS = [
    {"ingredient_id": "I001", "ingredient_name": "Basmati Rice", "unit": "kg"},
    {"ingredient_id": "I002", "ingredient_name": "Chicken", "unit": "kg"},
    {"ingredient_id": "I003", "ingredient_name": "Paneer", "unit": "kg"},
    {"ingredient_id": "I004", "ingredient_name": "Cooking Oil", "unit": "litre"},
    {"ingredient_id": "I005", "ingredient_name": "Onion", "unit": "kg"},
    {"ingredient_id": "I006", "ingredient_name": "Tomato", "unit": "kg"},
]

# -------------------- RECIPES --------------------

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

# -------------------- INVENTORY --------------------

INVENTORY = [
    {"inventory_id": "INV001", "ingredient_id": "I001", "available_quantity": 20, "unit": "kg"},
    {"inventory_id": "INV002", "ingredient_id": "I002", "available_quantity": 8, "unit": "kg"},
    {"inventory_id": "INV003", "ingredient_id": "I003", "available_quantity": 5, "unit": "kg"},
    {"inventory_id": "INV004", "ingredient_id": "I004", "available_quantity": 15, "unit": "litre"},
    {"inventory_id": "INV005", "ingredient_id": "I005", "available_quantity": 10, "unit": "kg"},
    {"inventory_id": "INV006", "ingredient_id": "I006", "available_quantity": 6, "unit": "kg"},
]

INDIAN_CITIES = [
    "Hyderabad",
    "Vijayawada",
    "Kavali",
    "Nellore",
    "Guntur",
    "Chennai",
    "Bengaluru",
    "Visakhapatnam",
]


# -------------------- SALES GENERATION --------------------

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


# -------------------- CUSTOMER ORDER GENERATION --------------------

def generate_orders(count=100):
    """Generate fictional Indian restaurant customer orders."""

    orders = []

    for number in range(1, count + 1):
        dish = random.choice(DISHES)
        quantity = random.randint(1, 5)
        unit_price = dish["selling_price_inr"]

        orders.append({
            "order_id": f"ORD{number:05d}",
            "customer_name": fake.name(),
            "city": random.choice(INDIAN_CITIES),
            "order_date": fake.date_between(
                start_date="-90d",
                end_date="today"
            ).isoformat(),
            "dish_id": dish["dish_id"],
            "dish_name": dish["dish_name"],
            "quantity": quantity,
            "unit_price_inr": unit_price,
            "total_amount_inr": quantity * unit_price,
            "order_type": random.choice(
                ["Dine-in", "Takeaway", "Delivery"]
            ),
            "payment_method": random.choice(
                ["UPI", "Cash", "Card"]
            ),
        })

    return orders


# -------------------- LLM SCENARIO GENERATION --------------------

def generate_llm_scenarios():
    """Generate fictional restaurant scenarios using Groq LLM."""

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("\nGROQ_API_KEY not found. Skipping LLM scenarios.")
        return None

    model = os.getenv("LLM_MODEL", "openai/gpt-oss-120b")

    prompt = """
Generate exactly 5 fictional Indian restaurant scenarios
for a Kitchen Prep Forecast AI Agent.

Return ONLY a valid JSON object in this format:

{
  "scenarios": [
    {
      "scenario_id": "SC001",
      "scenario_title": "Short title",
      "restaurant_context": "Fictional restaurant context",
      "problem": "Operational problem",
      "expected_agent_action": "Expected AI agent action",
      "priority": "High",
      "city": "Hyderabad",
      "estimated_impact_inr": 2500
    }
  ]
}

Requirements:
- Generate exactly 5 scenarios.
- Use Indian restaurant context.
- Use realistic Indian Rupee amounts.
- Include stock shortage, demand increase,
  food wastage, weekend demand and replenishment.
- All records must be fictional.
- Do not include real customer information.
- estimated_impact_inr must be a number.
"""

    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "max_completion_tokens": 2500,
        "reasoning_effort": "low",
        "include_reasoning": False,
        "response_format": {
            "type": "json_object"
        }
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
        with urllib.request.urlopen(request, timeout=90) as response:
            result = json.loads(
                response.read().decode("utf-8")
            )

        content = result["choices"][0]["message"]["content"].strip()

        if content.startswith("```"):
            content = content.replace("```json", "", 1)
            content = content.replace("```", "").strip()

        generated = json.loads(content)
        scenarios = generated["scenarios"]

        required_fields = {
            "scenario_id",
            "scenario_title",
            "restaurant_context",
            "problem",
            "expected_agent_action",
            "priority",
            "city",
            "estimated_impact_inr",
        }

        if len(scenarios) != 5:
            raise ValueError("Expected exactly 5 scenarios.")

        for scenario in scenarios:
            missing = required_fields - scenario.keys()

            if missing:
                raise ValueError(
                    f"Missing scenario fields: {sorted(missing)}"
                )

        print("\nLLM generated 5 valid scenarios.")
        return scenarios

    except urllib.error.HTTPError as error:
        print(f"\nGroq API error: HTTP {error.code}")
        print("Reason:", error.reason)

        details = error.read().decode(
            "utf-8", errors="replace"
        )

        print("Error details:", repr(details))

    except urllib.error.URLError as error:
        print("\nNetwork connection error:", error.reason)

    except (KeyError, ValueError, TypeError) as error:
        print("\nLLM response validation failed:", error)

    except Exception as error:
        print("\nLLM scenario generation failed:", error)

    return None


# -------------------- SAVE JSON FILES --------------------

def save_json(filename, records):
    path = DATA_DIR / filename

    path.write_text(
        json.dumps(records, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"Created {filename}: {len(records)} records")


# -------------------- MAIN FUNCTION --------------------

def main():
    DATA_DIR.mkdir(exist_ok=True)

    datasets = {
        "dishes.json": DISHES,
        "sales.json": generate_sales(),
        "ingredients.json": INGREDIENTS,
        "recipes.json": RECIPES,
        "inventory.json": INVENTORY,
        "orders.json": generate_orders(100),
    }

    scenarios = generate_llm_scenarios()

    for filename, records in datasets.items():
        save_json(filename, records)

    if scenarios is not None:
        save_json("llm_scenarios.json", scenarios)

    print("\nSynthetic restaurant datasets generated.")
    print("Customer and order records are fictional.")

    if scenarios is None:
        print("LLM scenarios were not generated. Check the API error above.")


if __name__ == "__main__":
    main()
