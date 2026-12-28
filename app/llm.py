"""Picks the language model for the Kitchen Prep Forecast Agent."""

import os
import re
import uuid

from langchain_core.messages import (
    AIMessage,
    BaseMessage,
    HumanMessage,
    ToolMessage,
)


class OfflineLLM:
    """Rule-based model for testing restaurant tools without an API key."""

    def __init__(self):
        self.available_tools = []

    def bind_tools(self, tools):
        self.available_tools = tools
        return self

    def invoke(self, messages: list[BaseMessage]) -> AIMessage:
        last = messages[-1]

        if isinstance(last, ToolMessage):
            if last.name in ("lookup_record", "send_message", "send_kitchen_message"):
               return AIMessage(content=f"Here is what I found: {last.content}")

            return AIMessage(
                content=f"Here is your restaurant report:\n{last.content}"
            )

        original_text = (
            last.content if isinstance(last, HumanMessage) else ""
        )
        original_text = str(original_text).strip()
        text = original_text.lower()

        # 1. Purchase requests
        if any(word in text for word in [
            "purchase request",
            "create purchase",
            "buy ingredients",
            "order ingredients",
        ]):
            return _call("create_purchase_request", {})

        # 2. Kitchen messages - check before inventory keywords
        if any(word in text for word in [
            "kitchen message",
            "kitchen team",
            "head chef",
            "message the chef",
            "message kitchen",
        ]) and any(word in text for word in ["send", "message", "reminder"]):
            recipient = "Kitchen Team"
            if "head chef" in text:
                recipient = "Head Chef"

            return _call(
                "send_kitchen_message",
                {
                    "to": recipient,
                    "text": original_text,
                },
            )

        # 3. General messages and reminders
        if any(word in text for word in ["send", "message", "reminder"]):
            match = re.search(
                r"send\s+(\w+)(?:\s+a\s+message)?(?:\s+saying|\s+that|:|,|\s+about)?\s*(.*)",
                original_text,
                re.I,
            )

            recipient = "Manager"
            if match:
                recipient = match.group(1)
                message_text = match.group(2).strip()
            else:
                message_text = original_text

            if not message_text:
                message_text = original_text

            return _call(
                "send_message",
                {"to": recipient, "text": message_text},
            )

        # 4. Calendar events
        if any(word in text for word in [
            "calendar",
            "upcoming event",
            "upcoming events",
            "restaurant events",
            "events affecting demand",
        ]):
            return _call("get_calendar_signals", {"days_ahead": 30})

        # 5. Station-wise preparation list
        if any(word in text for word in [
            "prep list",
            "preparation list",
            "station-wise",
            "station wise",
            "kitchen preparation",
        ]):
            return _call("generate_prep_list", {})

        # 6. Inventory and shortages
        if any(word in text for word in [
            "inventory",
            "stock",
            "shortage",
            "shortages",
            "running short",
            "out of stock",
            "available ingredients",
        ]):
            return _call("check_inventory", {})

        # 7. Ingredient calculation
        if any(word in text for word in [
            "ingredient",
            "ingredients",
            "quantity required",
            "raw materials",
        ]):
            return _call("calculate_ingredients", {})

        # 8. Demand forecasting
        if any(word in text for word in [
            "forecast",
            "demand",
            "tomorrow's sales",
            "tomorrow sales",
            "dish sales",
            "predict",
        ]):
            return _call("forecast_demand", {})

        # 9. Record lookup
        found = re.search(
            r"(?:find|look ?up|search)\s+(.+)",
            original_text,
            re.I,
        )

        if found:
            return _call(
                "lookup_record",
                {"query": found.group(1).strip(" .?!")},
            )

        return AIMessage(
            content=(
                "Welcome to the Kitchen Prep Forecast Agent!\n\n"
                "You can ask me to:\n"
                "1. Forecast tomorrow's dish demand.\n"
                "2. Calculate required ingredients.\n"
                "3. Check inventory shortages.\n"
                "4. Generate a station-wise prep list.\n"
                "5. Check upcoming calendar events.\n"
                "6. Request a message or purchase request (approval required).\n"
            )
        )


def _call(name: str, args: dict) -> AIMessage:
    """Create a tool call for LangGraph."""

    return AIMessage(
        content="",
        tool_calls=[
            {
                "name": name,
                "args": args,
                "id": f"call_{uuid.uuid4().hex[:8]}",
            }
        ],
    )


def get_llm():
    """Load the configured language model or use OfflineLLM."""

    model = os.getenv("LLM_MODEL", "").strip()

    if not model:
        return OfflineLLM()

    from langchain.chat_models import init_chat_model

    return init_chat_model(model, temperature=0)
