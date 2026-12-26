import json
import pytest

from app.tools import TOOLS, NEEDS_APPROVAL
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


def test_lookup_finds_by_city():
    hits = json.loads(lookup_record.invoke({"query": "Hyderabad"}))
    assert hits
    assert all(h["city"] == "Hyderabad" for h in hits)
    assert len(hits) <= 5


def test_lookup_empty_query_returns_nothing():
    assert lookup_record.invoke({"query": "  "}) == "[]"


def test_send_message_is_demo_only():
    assert "(demo)" in send_message.invoke({"to": "Ravi", "text": "hello"})


def test_all_tools_are_registered():
    tool_names = {tool.name for tool in TOOLS}
    expected = {
        "lookup_record", "send_message", "forecast_demand",
        "calculate_ingredients", "check_inventory", "generate_prep_list",
        "create_purchase_request", "get_calendar_signals",
        "send_kitchen_message",
    }
    assert expected.issubset(tool_names)


def test_risky_tools_require_approval():
    assert {"send_message", "send_kitchen_message", "create_purchase_request"}.issubset(NEEDS_APPROVAL)


def test_forecast_demand_returns_valid_forecasts():
    forecasts = json.loads(forecast_demand.invoke({}))
    assert isinstance(forecasts, list)
    for dish in forecasts:
        assert dish["dish_id"]
        assert dish["dish_name"]
        assert dish["station"]
        assert dish["forecast_quantity"] >= 0


def test_calculate_ingredients_returns_valid_requirements():
    requirements = json.loads(calculate_ingredients.invoke({}))
    assert isinstance(requirements, list)
    for item in requirements:
        assert item["ingredient_name"]
        assert item["required_quantity"] >= 0
        assert item["unit"]


def test_check_inventory_returns_valid_status():
    results = json.loads(check_inventory.invoke({}))
    assert isinstance(results, list)
    for item in results:
        assert item["status"] in {"SHORTAGE", "SUFFICIENT"}
        assert item["required_quantity"] >= 0
        assert item["available_quantity"] >= 0
        assert item["shortage_quantity"] >= 0


def test_generate_prep_list_returns_station_groups():
    prep_list = json.loads(generate_prep_list.invoke({}))
    assert isinstance(prep_list, dict)
    for station, dishes in prep_list.items():
        assert station
        assert isinstance(dishes, list)
        for dish in dishes:
            assert dish["dish_name"]
            assert dish["forecast_quantity"] >= 0


def test_create_purchase_request_is_demo_only():
    result = create_purchase_request.invoke({})
    assert (
        "DEMO_PURCHASE_REQUEST_CREATED" in result
        or "No purchase required" in result
    )


def test_calendar_signals_are_sorted():
    signals = json.loads(get_calendar_signals.invoke({}))
    assert isinstance(signals, list)
    dates = [event["event_date"] for event in signals]
    assert dates == sorted(dates)


def test_calendar_signals_reject_negative_days():
    with pytest.raises(ValueError):
        get_calendar_signals.invoke({"days_ahead": -1})


def test_send_kitchen_message_is_demo_only():
    result = send_kitchen_message.invoke({
        "to": "Head Chef",
        "text": "Tomorrow prep list is ready.",
    })
    assert "(demo)" in result
    assert "Head Chef" in result


def test_send_kitchen_message_rejects_empty_recipient():
    with pytest.raises(ValueError):
        send_kitchen_message.invoke({
            "to": " ",
            "text": "Tomorrow prep list is ready.",
        })


def test_send_kitchen_message_rejects_empty_text():
    with pytest.raises(ValueError):
        send_kitchen_message.invoke({
            "to": "Head Chef",
            "text": " ",
        })
