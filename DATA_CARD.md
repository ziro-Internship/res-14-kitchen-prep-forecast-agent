# Data Card – RES-14 Kitchen Prep Forecast Agent

## 1. Dataset Overview

This project uses synthetic restaurant operational data to develop and evaluate an AI-powered Kitchen Prep Forecast Agent.

The dataset represents an Indian restaurant environment, including menu items, historical sales, ingredients, recipes, inventory, and customer orders.

The project uses Hyderabad, Telangana, as its regional context.

## 2. Data Generation Methodology

The synthetic data generation methodology combines Python, Faker, and LLM-assisted generation.

- **Python:** Generates structured JSON datasets, sales quantities, order records, inventory values, and recipe relationships.
- **Faker (`en_IN`):** Generates fictional Indian-style customer names and location-related values.
- **Python Random:** Generates synthetic quantities, payment methods, and demand variations.
- **LLM (Groq API):** Supports the generation of fictional restaurant kitchen scenarios, regional menu descriptions, and contextual demand assumptions.
- **Fixed Random Seed:** Supports reproducibility of Python and Faker-generated records.

### LLM-assisted generation workflow

1. Define the restaurant context, regional menu, and kitchen requirements.
2. Use an LLM to generate fictional kitchen scenarios and contextual assumptions.
3. Validate generated content before using it.
4. Use Python to structure and save the datasets as JSON.
5. Use Faker and seeded random generation for reproducible synthetic records.

LLM-generated scenarios are optional and depend on API configuration. They are not included in the verified dataset counts below unless generated and saved separately.

## 3. Dataset Files and Verified Record Counts

The following counts were verified directly from the generated JSON files.

| File | Actual records | Description |
|---|---:|---|
| dishes.json | 5 | Restaurant menu items |
| sales.json | 450 | Historical synthetic sales |
| ingredients.json | 6 | Ingredient information |
| recipes.json | 11 | Dish-to-ingredient mappings |
| inventory.json | 6 | Available ingredient stock |
| orders.json | 100 | Synthetic customer orders |
| sample.json | 50 | Sample records |

**Core dataset records:** 578
**Total records across all listed JSON files:** 628

Note: The sample dataset is counted separately and may overlap with the core datasets. These figures represent file record counts, not necessarily unique business transactions.

## 4. Indian Regional Context

The dataset uses an Indian restaurant context with Hyderabad-inspired menu and operational assumptions.

### Currency and measurements
- Currency: Indian Rupees (INR / ₹).
- Ingredient measurements: Kilograms and litres.
- Location context: Hyderabad, Telangana, India.

### Regional menu examples
- Chicken Biryani
- Vegetable Biryani
- Paneer Butter Masala
- Other Indian restaurant dishes.

### Festival and seasonal context

Relevant Indian festivals and occasions considered for future demand modelling include:

- Sankranti
- Ugadi
- Ramzan and Eid
- Bonalu
- Bathukamma
- Diwali

These festivals can influence hypothetical customer demand, menu popularity, ingredient requirements, and kitchen preparation planning.

Festival-related demand changes are illustrative assumptions, not observations from real restaurants.

## 5. Data Characteristics

- Synthetic Indian restaurant menu and kitchen station information.
- Prices represented in Indian Rupees.
- Ingredient measurements in kilograms and litres.
- Historical sales covering 90 days.
- Fictional customer names and city information.
- Synthetic order quantities and payment methods.
- Weekend demand variation.
- Hyderabad regional food context.
- Potential festival-related demand scenarios.

## 6. Privacy and Ethics

- No real customer information is used.
- No actual restaurant transaction records are included.
- All generated customer and order records are fictional.
- No personally identifiable customer information is intentionally included.
- Data is intended only for development, demonstration, and testing.

## 7. Known Limitations

- Synthetic sales may not represent actual restaurant demand.
- Festival and seasonal demand patterns are illustrative.
- Ingredient quantities and recipes are sample values.
- Inventory values are synthetic.
- LLM-generated scenarios may vary between runs.
- Forecast accuracy requires evaluation using suitable real-world historical data before production deployment.

## 8. Intended Use

The datasets support the Kitchen Prep Forecast Agent in:

1. Forecasting tomorrow's dish demand.
2. Calculating required ingredient quantities.
3. Checking available inventory.
4. Identifying potential ingredient shortages.
5. Generating station-wise kitchen preparation lists.
6. Supporting human-reviewed kitchen preparation decisions.

## 9. Reproducibility

The Python data generator uses fixed seeds for Faker and Python random generation.

Sales dates are calculated relative to the date when the generator runs.

LLM-generated scenarios are optional and may vary between executions depending on the model response and API configuration.

## 10. Project Information

**Project:** RES-14 – Kitchen Prep Forecast Agent
**Data type:** Synthetic restaurant operational data
**Regional context:** Hyderabad, India
**Currency:** Indian Rupees (INR)
**Storage format:** JSON
