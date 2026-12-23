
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

        # Handle tool results
        if isinstance(last, ToolMessage):
            if last.name == "lookup_record":
                return AIMessage(
                    content=f"Here is what I found: {last.content}"
                )

            if last.name == "send_message":
                return AIMessage(content=last.content)

            return AIMessage(
                content=f"Here is your restaurant report:\n{last.content}"
            )

        original_text = (
            last.content if isinstance(last, HumanMessage) else ""
        )
        original_text = str(original_text).strip()
        text = original_text.lower()
        
        # Purchase request (must be checked before inventory keywords)
        if any(word in text for word in [
            "purchase request",
            "create purchase",
            "buy ingredients",
            "order ingredients",
        ]):
            return _call("create_purchase_request", {})


        # 1. Station-wise kitchen preparation list
        if any(word in text for word in [
            "prep list",
            "preparation list",
            "station-wise",
            "station wise",
            "kitchen preparation",
        ]):
            return _call("generate_prep_list", {})

        # 2. Inventory and stock checking
        if any(word in text for word in [
            "inventory",
            "stock",
            "shortage",
            "available ingredients",
        ]):
            return _call("check_inventory", {})

        # 3. Ingredient calculation
        if any(word in text for word in [
            "ingredient",
            "ingredients",
            "quantity required",
            "raw materials",
        ]):
            return _call("calculate_ingredients", {})

        # 4. Demand forecasting
        if any(word in text for word in [
            "forecast",
            "demand",
            "tomorrow's sales",
            "tomorrow sales",
            "dish sales",
        ]):
            return _call("forecast_demand", {})

        # 5. Existing record lookup tool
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

        # 6. Existing message tool
        sent = re.search(
            r"(?:send|message)\s+(\w+)\s*[:,-]\s*(.+)",
            original_text,
            re.I,
        )

        if sent:
            return _call(
                "send_message",
                {
                    "to": sent.group(1),
                    "text": sent.group(2).strip(),
                },
            )

        # 7. Default response
        return AIMessage(
            content=(
                "Welcome to the Kitchen Prep Forecast Agent!\n\n"
                "You can ask me to:\n"
                "1. Forecast tomorrow's dish demand.\n"
                "2. Calculate required ingredients.\n"
                "3. Check inventory shortages.\n"
                "4. Generate a station-wise prep list.\n"
            )
        )


def _call(name: str, args: dict) -> AIMessage:
    """Create a tool call for the LangGraph agent."""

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
    """Load the configured LLM or use OfflineLLM."""

    model = os.getenv("LLM_MODEL", "").strip()

    if not model:
        return OfflineLLM()

    from langchain.chat_models import init_chat_model

    return init_chat_model(model, temperature=0)
