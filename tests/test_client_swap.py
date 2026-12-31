
"""Day 17: Verify that the same agent supports different clients."""

import yaml

from app.client_config import load_client_config
from app.graph import build_graph
from app.llm import OfflineLLM
from langchain_core.messages import HumanMessage


def create_client_file(path, client_name, city, currency, approvals):
    config = {
        "client_name": client_name,
        "business_type": "restaurant",
        "city": city,
        "language": "en",
        "timezone": "Asia/Kolkata",
        "contact_hours": "09:00-21:00",
        "currency": currency,
        "needs_approval": approvals,
    }
    path.write_text(yaml.safe_dump(config), encoding="utf-8")


def test_same_agent_supports_two_clients_with_config_changes(tmp_path):
    # Client A: Hyderabad restaurant requires approval.
    client_a_path = tmp_path / "client_a.yaml"
    create_client_file(
        client_a_path,
        "Hyderabad Restaurant",
        "Hyderabad",
        "INR",
        ["send_message"],
    )

    # Client B: Bengaluru restaurant has a different approval policy.
    client_b_path = tmp_path / "client_b.yaml"
    create_client_file(
        client_b_path,
        "Bengaluru Restaurant",
        "Bengaluru",
        "INR",
        [],
    )

    client_a = load_client_config(client_a_path)
    client_b = load_client_config(client_b_path)

    # Same graph implementation and same model for both clients.
    graph_a = build_graph(
        llm=OfflineLLM(),
        client_config=client_a,
    )
    graph_b = build_graph(
        llm=OfflineLLM(),
        client_config=client_b,
    )

    message = "send Ravi: your order is ready"

    out_a = graph_a.invoke(
        {"messages": [HumanMessage(content=message)]},
        {"configurable": {"thread_id": "client-a"}},
    )

    out_b = graph_b.invoke(
        {"messages": [HumanMessage(content=message)]},
        {"configurable": {"thread_id": "client-b"}},
    )

    # Client A must pause for human approval.
    assert out_a["pending_action"]["name"] == "send_message"

    # Client B follows its own configuration and executes the demo tool.
    assert not out_b.get("pending_action")
    assert "(demo) message to Ravi" in out_b["messages"][-1].content

    assert client_a["client_name"] != client_b["client_name"]
    assert client_a["city"] != client_b["city"]
