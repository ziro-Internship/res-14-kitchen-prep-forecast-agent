
"""Restaurant tools for the Kitchen Prep Forecast Agent."""

import json
from collections import defaultdict
from pathlib import Path
from datetime import date, timedelta
from app.tools.example_tool import send_message

from langchain_core.tools import tool

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def load_data(filename):
    """Load a restaurant JSON dataset."""
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {filename}")

    return json.loads(path.read_text(encoding="utf-8-sig"))


@tool
def forecast_demand() -> str:
    """Forecast tomorrow's dish demand using the average sales of the last 7 days."""
    sales = load_data("sales.json")
    dishes = load_data("dishes.json")

    dish_totals = defaultdict(list)

    dates = sorted({row["sale_date"] for row in sales})
    recent_dates = dates[-7:]

    for row in sales:
        if row["sale_date"] in recent_dates:
            dish_totals[row["dish_id"]].append(row["quantity_sold"])

    forecasts = []

    for dish in dishes:
        quantities = dish_totals.get(dish["dish_id"], [])
        if not quantities:
            continue

        average = sum(quantities) / len(quantities)
        forecasts.append({
            "dish_id": dish["dish_id"],
            "dish_name": dish["dish_name"],
            "station": dish["station"],
            "average_daily_sales": round(average, 2),
            "forecast_quantity": round(average),
        })

    return json.dumps(forecasts, indent=2)


@tool
def calculate_ingredients() -> str:
    """Calculate ingredient quantities needed from tomorrow's demand forecast."""
    forecast = json.loads(forecast_demand.invoke({}))
    recipes = load_data("recipes.json")
    ingredients = load_data("ingredients.json")

    requirements = defaultdict(float)

    for dish in forecast:
        for recipe in recipes:
            if recipe["dish_id"] == dish["dish_id"]:
                key = recipe["ingredient_id"]
                requirements[key] += (
                    dish["forecast_quantity"] *
                    recipe["quantity_per_portion"]
                )

    results = []

    for ingredient in ingredients:
        ingredient_id = ingredient["ingredient_id"]

        if ingredient_id in requirements:
            results.append({
                "ingredient_name": ingredient["ingredient_name"],
                "required_quantity": round(requirements[ingredient_id], 2),
                "unit": ingredient["unit"],
            })

    return json.dumps(results, indent=2)


@tool
def check_inventory() -> str:
    """Compare required ingredients with available inventory and identify shortages."""
    requirements = json.loads(calculate_ingredients.invoke({}))
    inventory = load_data("inventory.json")
    ingredients = load_data("ingredients.json")

    stock = {
        row["ingredient_id"]: row["available_quantity"]
        for row in inventory
    }

    ingredient_ids = {
        row["ingredient_name"]: row["ingredient_id"]
        for row in ingredients
    }

    results = []

    for item in requirements:
        ingredient_id = ingredient_ids[item["ingredient_name"]]
        available = stock.get(ingredient_id, 0)
        required = item["required_quantity"]

        results.append({
            "ingredient_name": item["ingredient_name"],
            "required_quantity": required,
            "available_quantity": available,
            "shortage_quantity": round(max(0, required - available), 2),
            "status": "SHORTAGE" if required > available else "SUFFICIENT",
            "unit": item["unit"],
        })

    return json.dumps(results, indent=2)


@tool
def generate_prep_list() -> str:
    """Generate a station-wise kitchen preparation list for tomorrow."""
    forecast = json.loads(forecast_demand.invoke({}))

    prep_list = defaultdict(list)

    for dish in forecast:
        prep_list[dish["station"]].append({
            "dish_name": dish["dish_name"],
            "forecast_quantity": dish["forecast_quantity"],
        })

    return json.dumps(dict(prep_list), indent=2)


@tool
def create_purchase_request() -> str:
    """Create a demo purchase request for ingredients with shortages. Requires human approval."""
    inventory_status = json.loads(check_inventory.invoke({}))

    purchase_items = [
        {
            "ingredient_name": item["ingredient_name"],
            "quantity": item["shortage_quantity"],
            "unit": item["unit"],
        }
        for item in inventory_status
        if item["shortage_quantity"] > 0
    ]

    if not purchase_items:
        return "No purchase required. All ingredients have sufficient stock."

    return json.dumps({
        "status": "DEMO_PURCHASE_REQUEST_CREATED",
        "items": purchase_items,
        "message": "Demo only. No real purchase has been made."
    }, indent=2)
@tool
def get_calendar_signals(days_ahead: int = 30) -> str:
    """Get upcoming calendar events and their expected restaurant demand impact."""
    if days_ahead < 0:
        raise ValueError("days_ahead cannot be negative")

    events = load_data("calendar_events.json")

    today = date.today()
    end_date = today + timedelta(days=days_ahead)

    signals = []

    for event in events:
        event_date = date.fromisoformat(event["event_date"])

        if today <= event_date <= end_date:
            signals.append({
                "event_name": event["event_name"],
                "event_date": event["event_date"],
                "event_type": event["event_type"],
                "expected_demand_impact": event["expected_demand_impact"],
                "notes": event["notes"],
            })

    signals.sort(key=lambda item: item["event_date"])

    return json.dumps(signals, indent=2)


@tool
def send_kitchen_message(to: str, text: str) -> str:
    """Prepare a demo kitchen message. Requires human approval."""
    if not to.strip():
        raise ValueError("Recipient cannot be empty")

    if not text.strip():
        raise ValueError("Message cannot be empty")

    return send_message.invoke({
        "to": to,
        "text": text,
    })
