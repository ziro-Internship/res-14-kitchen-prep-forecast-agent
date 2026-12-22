# RES-14 · Kitchen Prep Forecast Agent

An AI-powered restaurant kitchen planning agent that forecasts tomorrow's dish demand and generates station-wise food preparation plans to reduce food waste and stock-outs.

Built in the **Ziro.digital 20-Day Agent Internship**.

## Who uses it

This agent is designed for restaurant managers, head chefs, kitchen supervisors, and inventory managers in small and medium-sized restaurants and cafes.

It helps users who currently depend on manual sales analysis and experience-based food preparation planning.

See [PROBLEM.md](PROBLEM.md) for complete user details and requirements.

## What it does

- Analyses historical restaurant sales data.
- Forecasts the next day's demand for each menu item.
- Calculates ingredient requirements using recipe data.
- Generates station-wise kitchen preparation lists.
- Checks available inventory and identifies potential shortages.
- Provides AI-powered kitchen planning recommendations.

## How it works

The agent follows a structured workflow:

1. Load historical sales, menu, recipe, and inventory data.
2. Analyse sales patterns and forecast dish demand.
3. Calculate ingredient requirements.
4. Compare requirements against available stock.
5. Generate station-wise preparation tasks.
6. Present recommendations for manager review.

```text
START
  |
Load Restaurant Data
  |
Forecast Dish Demand
  |
Calculate Ingredients
  |
Check Inventory
  |
Generate Station-wise Prep List
  |
Manager Review
  |
END
```

The detailed agent architecture will be documented in [DESIGN.md](DESIGN.md).

## Run it

Create and activate a Python virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

Configure environment variables using `.env.example` if required.

Generate synthetic sample data:

```bash
python scripts/generate_data.py --rows 200
```

Run the agent:

```bash
python -m app.graph
```

Start the API:

```bash
uvicorn app.api:app --reload
```

API address: http://localhost:8000

## Tests and evaluations

Run tests:

```bash
pytest -q
```

Run agent evaluations:

```bash
python evals/run_evals.py
```

## Deployment

Run using Docker Compose:

```bash
docker compose up --build
```

Live demo: To be added.

Demo video: To be added.

## Repo map

| Path | Purpose |
|---|---|
| `PROBLEM.md` | Users, pain points, and user stories |
| `DATA_SCHEMA.md` | Data tables and relationships |
| `scripts/` | Synthetic data generation |
| `data/` | Sample datasets |
| `DATA_CARD.md` | Dataset documentation |
| `DESIGN.md` | Agent architecture and workflow |
| `app/tools/` | Agent tools |
| `app/prompts/` | AI prompts |
| `app/llm.py` | Language model configuration |
| `app/graph.py` | Agent workflow |
| `app/state.py` | Agent state |
| `app/api.py` | API endpoints |
| `tests/` | Automated tests |
| `evals/` | Agent evaluation |
| `config/` | Project configuration |

## Safety and data rules

- Use synthetic data for development and testing.
- Never commit `.env` files or API keys.
- Never upload real customer or personal information.
- Require human approval before risky or irreversible actions.
- Treat inventory and preparation recommendations as suggestions for manager review.

## Project status

Currently in development as part of the Ziro.digital 20-Day Agent Internship.