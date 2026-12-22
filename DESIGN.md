# Agent Design – RES-14 Kitchen Prep Forecast Agent

## 1. Graph Architecture

The agent follows a step-by-step workflow to forecast dish demand and prepare kitchen plans.

```mermaid
flowchart TD
    A([START]) --> B[Receive Restaurant Data]
    B --> C[Analyze Historical Sales]
    C --> D[Forecast Tomorrow's Dish Demand]
    D --> E[Calculate Ingredient Requirements]
    E --> F[Check Available Inventory]
    F --> G[Identify Ingredient Shortages]
    G --> H[Generate Station-wise Prep List]
    H --> I{External Action Required?}
    I -->|No| J[Display Forecast and Prep Plan]
    I -->|Yes| K[Request Human Approval]
    K -->|Approved| L[Execute Approved Action]
    K -->|Rejected| M[Cancel Action]
    L --> J
    M --> J
    J --> N([END])
```

## 2. Agent State

The agent state stores conversation details and information generated during the forecasting workflow.

| Key | What it holds |
|---|---|
| messages | Chat history between the user and agent |
| pending_action | An external or risky action waiting for approval |
| approved | Human approval status |
| sales_data | Historical dish sales records |
| demand_forecast | Predicted demand for each dish |
| ingredient_requirements | Ingredients and quantities required |
| inventory_status | Available stock and shortage information |
| prep_list | Station-wise kitchen preparation plan |

Note: Additional forecasting state fields will be implemented as the project develops.

## 3. Agent Tools

The following tools are planned for the Kitchen Prep Forecast Agent.

| Tool | What it does | Needs approval? |
|---|---|---|
| load_sales_data | Loads historical restaurant sales | No |
| forecast_demand | Predicts tomorrow's dish demand | No |
| calculate_ingredients | Calculates ingredient requirements | No |
| check_inventory | Checks available ingredient stock | No |
| generate_prep_list | Creates station-wise preparation lists | No |
| create_purchase_request | Prepares a purchase request for shortages | Yes |

## 4. Human Approval Points

Human approval is required before performing external or risky actions.

- Purchase requests: The restaurant manager must approve ingredient purchase requests.
- Inventory updates: A person must approve changes to actual inventory records.
- External communication: Any message sent to suppliers must receive human approval.

Forecasting, ingredient calculations, inventory checking, and prep-list generation are read-only or planning operations and do not require approval.

## 5. What the Agent Must Never Do

- Never invent sales records, ingredient quantities, or inventory values.
- Never generate forecasts without checking the available historical data.
- Never execute a purchase request without human approval.
- Never change actual inventory records without authorization.
- Never recommend ingredient quantities without using recipe information.
- Never hide possible ingredient shortages.
- Never expose private restaurant or business information.
- Clearly communicate when data is missing or a forecast is uncertain.

## 6. Expected Output

The agent should generate:

1. Tomorrow's predicted demand for each dish.
2. Ingredient quantities required for the predicted demand.
3. Available inventory and possible shortages.
4. Station-wise kitchen preparation lists.
5. Recommendations to reduce food waste and prevent stock-outs.

**Project Goal:** Help restaurant managers and kitchen teams plan food preparation accurately, reduce over-production, and avoid ingredient shortages.