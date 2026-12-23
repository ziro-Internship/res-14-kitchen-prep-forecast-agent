
from typing import TypedDict, Optional, Any


class KitchenPrepState(TypedDict, total=False):
    # Restaurant datasets
    sales_data: list[dict[str, Any]]
    dishes: list[dict[str, Any]]
    ingredients: list[dict[str, Any]]
    recipes: list[dict[str, Any]]
    inventory: list[dict[str, Any]]

    # Forecasting results
    demand_forecast: list[dict[str, Any]]
    ingredient_requirements: list[dict[str, Any]]
    inventory_status: list[dict[str, Any]]
    low_stock_items: list[dict[str, Any]]

    # Kitchen preparation
    prep_list: list[dict[str, Any]]

    # Human approval
    pending_action: Optional[dict[str, Any]]
    approved: Optional[bool]

    # Final response
    messages: list[str]
    final_report: Optional[str]
