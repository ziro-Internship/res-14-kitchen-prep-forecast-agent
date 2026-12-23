
def generate_llm_scenarios():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("GROQ_API_KEY not found. Skipping LLM scenario generation.")
        return []

    model = os.getenv("LLM_MODEL", "openai/gpt-oss-120b")

    prompt = """
Create exactly 5 realistic fictional scenarios for an Indian restaurant kitchen.

Each scenario should describe a kitchen situation involving demand,
ingredient stock, low inventory, food preparation, or possible stock-outs.

Return ONLY a valid JSON array.

Each object must contain:
- scenario_id
- scenario
- expected_action

Use fictional Indian restaurant examples.
Do not include real customer information.
"""

    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You generate fictional synthetic restaurant data. "
                    "Return valid JSON only."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.3,
        "max_tokens": 2000
    }

    request = urllib.request.Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.loads(response.read().decode("utf-8"))

        content = result["choices"][0]["message"]["content"].strip()

        if content.startswith("```"):
            content = content.split("\n", 1)[1]
            content = content.rsplit("```", 1)[0].strip()

        scenarios = json.loads(content)

        if not isinstance(scenarios, list):
            raise ValueError("LLM response is not a JSON array")

        print(f"LLM generated {len(scenarios)} scenarios.")
        return scenarios

    except urllib.error.HTTPError as error:
        print(f"Groq HTTP Error: {error.code}")
        print("Reason:", error.reason)
        print("Details:", error.read().decode("utf-8"))
        return []

    except (
        urllib.error.URLError,
        TimeoutError,
        KeyError,
        ValueError,
        json.JSONDecodeError
    ) as error:
        print(f"LLM generation failed: {error}")
        return []
