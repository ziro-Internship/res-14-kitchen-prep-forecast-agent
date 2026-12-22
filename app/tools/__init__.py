
"""Register all tools used by the Kitchen Prep Forecast Agent."""

from app.tools.example_tool import lookup_record, send_message

from app.tools.restaurant_tools import (
    forecast_demand,
    calculate_ingredients,
    check_inventory,
    generate_prep_list,
)

# All tools available to the LangGraph agent.
TOOLS = [
    lookup_record,
    send_message,
    forecast_demand,
    calculate_ingredients,
    check_inventory,
    generate_prep_list,
]

# Tools that require human approval before execution.
NEEDS_APPROVAL = {"send_message"}
