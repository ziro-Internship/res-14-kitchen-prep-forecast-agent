
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"


def load_json(filename):
    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_restaurant_data():
    return {
        "dishes": load_json("dishes.json"),
        "sales_data": load_json("sales.json"),
        "ingredients": load_json("ingredients.json"),
        "recipes": load_json("recipes.json"),
        "inventory": load_json("inventory.json"),
    }


if __name__ == "__main__":
    data = load_restaurant_data()

    for name, records in data.items():
        print(f"{name}: {len(records)} records")
