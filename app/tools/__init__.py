
"""Register all tools used by the Kitchen Prep Forecast Agent."""

from app.tools.example_tool import lookup_record, send_message

from app.tools.restaurant_tools import (
    forecast_demand,
    calculate_ingredients,
    check_inventory,
    generate_prep_list,
    create_purchase_request,
    get_calendar_signals,
    send_kitchen_message,
)

TOOLS = [
    lookup_record,
    send_message,
    forecast_demand,
    calculate_ingredients,
    check_inventory,
    generate_prep_list,
    create_purchase_request,
    get_calendar_signals,
    send_kitchen_message,
]

# Risky actions must receive human approval.
NEEDS_APPROVAL = {
    "send_message",
    "send_kitchen_message",
    "create_purchase_request",
}
