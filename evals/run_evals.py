
"""Day 15: run scripted conversations with Langfuse tracing."""

import sys
from pathlib import Path

import yaml
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

load_dotenv(ROOT / ".env")

from app.graph import build_graph  # noqa: E402
from app.tracing import get_langfuse_handler, flush_langfuse  # noqa: E402


def check(case: dict, out: dict) -> list[str]:
    problems = []
    reply = str(out["messages"][-1].content).lower()

    for word in case.get("expect_text", []):
        if word.lower() not in reply:
            problems.append(f"reply is missing '{word}'")

    tools = [
        call["name"]
        for message in out["messages"]
        if isinstance(message, AIMessage)
        for call in message.tool_calls
    ]

    if case.get("expect_tool") and case["expect_tool"] not in tools:
        problems.append(f"tool {case['expect_tool']} was not called")

    if case.get("expect_pending"):
        actual = (out.get("pending_action") or {}).get("name")
        if actual != case["expect_pending"]:
            problems.append(
                f"expected approval for {case['expect_pending']}"
            )

    return problems


def main() -> int:
    cases = yaml.safe_load(
        (ROOT / "evals" / "conversations.yaml").read_text(encoding="utf-8")
    )

    graph = build_graph()
    handler = get_langfuse_handler()

    rows = []
    passed = 0

    print("Langfuse tracing:", "Enabled" if handler else "Disabled")

    for case in cases:
        config = {
            "configurable": {"thread_id": f"day15-eval-{case['id']}"}
        }

        if handler:
            config["callbacks"] = [handler]

        out = graph.invoke(
            {"messages": [HumanMessage(content=case["say"])]},
            config,
        )

        problems = check(case, out)
        passed += not problems

        result = "PASS" if not problems else "FAIL"
        notes = "; ".join(problems)

        rows.append(f"| {case['id']} | {result} | {notes} |")
        print(f"{case['id']}: {result}")

    rate = round(100 * passed / max(len(cases), 1))

    report = "\n".join(
        [
            "# Eval report v2",
            "",
            f"Pass rate: **{rate}%** ({passed}/{len(cases)})",
            "",
            f"Langfuse tracing: **{'Enabled' if handler else 'Disabled'}**",
            "",
            "| Case | Result | Notes |",
            "|---|---|---|",
            *rows,
            "",
        ]
    )

    (ROOT / "evals" / "report.md").write_text(report, encoding="utf-8")

    if handler:
        flush_langfuse()

    print("\n" + report)

    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    raise SystemExit(main())
