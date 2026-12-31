
# Client Adoption Kit — Day 17

This kit explains how to onboard a new restaurant using the same Kitchen Prep Forecast Agent codebase.

## 1. Configure the client

Copy `config/client.yaml` and update:

- `client_name`
- `business_type`
- `city`
- `language`
- `timezone`
- `contact_hours`
- `currency`
- `needs_approval`

The application loads the selected configuration at startup.

To use a different configuration file, set `CLIENT_CONFIG_PATH` to its path before starting the application.

## 2. Prepare restaurant data

Prepare the restaurant's data using `DATA_SCHEMA.md`:

- dishes
- sales
- ingredients
- recipes
- inventory

Use the documented field names, data types, and relationships.

## 3. Configure the model and credentials

Set the model provider, model name, and required API keys in `.env`.

Never commit `.env` or share API credentials.

## 4. Start the application

Run:

```bash
docker compose up --build
```

The API runs on port 8000.

- Web chat: `http://localhost:8000/`
- Health check: `http://localhost:8000/health`

## 5. Connect a communication channel

The web chat is available in the application.

WhatsApp and Telegram require their respective channel integrations and credentials before use.

## 6. Human approval

Configure sensitive actions in `needs_approval`.

Supported actions:

- `send_message`
- `send_kitchen_message`
- `create_purchase_request`

The agent pauses for approval before executing configured actions.

## 7. Client swap test

Automated test:

```bash
python -m pytest tests/test_client_swap.py -v
```

Test result:

- Client A: Hyderabad Restaurant
- Client B: Bengaluru Restaurant
- Same `build_graph()` implementation
- Same `OfflineLLM()` model
- Different client YAML configurations
- Client A requires approval for `send_message`
- Client B uses a different approval policy

**Verified result:** 1 passed.

No real messages were sent. The test uses the demo tool implementation.

## 8. Onboarding principle

A new restaurant should be onboarded by changing its configuration, supplying its own correctly formatted data, and configuring its credentials.

The agent's shared application code and LangGraph workflow remain unchanged.
