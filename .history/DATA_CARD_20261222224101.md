# Data Card – RES-14 Kitchen Prep Forecast Agent

## 1. Dataset Overview

This project uses synthetic restaurant operational data to build and test an AI-powered Kitchen Prep Forecast Agent.

The data represents an Indian restaurant environment, including menu items, historical sales, ingredients, recipes, inventory, and customer orders.

## 2. Data Generation Method

The datasets are generated using:

- **Python:** Generates and saves structured JSON datasets.
- **Faker (`en_IN`):** Generates fictional Indian-style customer names and city names.
- **Python Random:** Generates synthetic sales quantities, order quantities, and payment methods.
- **LLM (Groq API):** Optionally generates fictional restaurant kitchen scenarios when an API key is configured.

A fixed random seed is used for reproducibility of Faker and random-generated records.

## 3. Dataset Files and Expected Records

| File | Expected records | Description |
|---|---:|---|
| dishes.json | 5 | Restaurant menu items |
| sales.json | 450 | 90 days of historical sales |
| ingredients.json | 6 | Ingredient information |
| recipes.json | 11 | Dish-to-ingredient mappings |
| inventory.json | 6 | Available ingredient stock |
| orders.json | 100 | Synthetic customer orders |
| llm_scenarios.json | Up to 5 | Optional LLM-generated scenarios |

## 4. Data Characteristics

- Indian restaurant menu and kitchen stations.
- Prices represented in Indian Rupees (INR).
- Ingredient measurements in kilograms and litres.
- Historical sales covering 90 days.
- Fictional customer names and city names.
- Synthetic order quantities and payment methods.
- Weekend sales demand variation.

## 5. Privacy and Ethics

- No real customer information is used.
- No actual restaurant transaction records are included.
- All generated customer and order records are fictional.
- The data is intended only for development, demonstration, and testing.

## 6. Known Limitations

- Synthetic sales may not represent actual restaurant demand.
- Seasonal trends, holidays, and special events are not fully represented.
- Ingredient quantities and recipes are illustrative.
- Inventory values are sample values.
- LLM-generated scenarios may vary between runs.
- Forecast accuracy needs evaluation using suitable real-world historical data before production use.

## 7. Intended Use

The datasets support the Kitchen Prep Forecast Agent in:

1. Forecasting tomorrow's dish demand.
2. Calculating required ingredient quantities.
3. Checking available inventory.
4. Identifying potential ingredient shortages.
5. Generating station-wise kitchen preparation lists.

## 8. Reproducibility

The generator uses fixed seeds for Faker and Python random data generation. Sales dates are calculated relative to the date when the script runs. LLM-generated scenarios are optional and may vary between executions.

**Project:** RES-14 – Kitchen Prep Forecast Agent  
**Data type:** Synthetic data  
**Currency:** Indian Rupees (INR)