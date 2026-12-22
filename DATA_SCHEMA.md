# Data Schema – RES-14 Kitchen Prep Forecast Agent

All data is synthetic. No real people or restaurant customer information is used.

## Tables

### 1. dishes

Stores restaurant menu information.

| Field | Type | Example | Notes |
|---|---|---|---|
| dish_id | text | D001 | Unique dish ID |
| dish_name | text | Chicken Biryani | Dish name |
| station | text | Biryani Station | Kitchen preparation station |
| selling_price_inr | integer | 180 | Selling price in INR |
| is_available | boolean | true | Whether the dish is available |

### 2. sales

Stores historical dish sales.

| Field | Type | Example | Notes |
|---|---|---|---|
| sale_id | text | S001 | Unique sale record |
| sale_date | date | 2026-12-18 | Date of sale |
| dish_id | text | D001 | References dishes |
| quantity_sold | integer | 45 | Number of portions sold |

### 3. ingredients

Stores ingredient information.

| Field | Type | Example | Notes |
|---|---|---|---|
| ingredient_id | text | I001 | Unique ingredient ID |
| ingredient_name | text | Basmati Rice | Ingredient name |
| unit | text | kg | Measurement unit |

### 4. recipes

Stores ingredient quantities required for each dish.

| Field | Type | Example | Notes |
|---|---|---|---|
| recipe_id | text | R001 | Unique recipe ID |
| dish_id | text | D001 | References dishes |
| ingredient_id | text | I001 | References ingredients |
| quantity_per_portion | float | 0.15 | Ingredient quantity per portion |
| unit | text | kg | Measurement unit |

### 5. inventory

Stores currently available ingredient stock.

| Field | Type | Example | Notes |
|---|---|---|---|
| inventory_id | text | INV001 | Unique inventory ID |
| ingredient_id | text | I001 | References ingredients |
| available_quantity | float | 20.0 | Current available stock |
| unit | text | kg | Measurement unit |
| last_updated | date | 2026-12-20 | Last stock update |

## Sample rows

### dishes

| dish_id | dish_name | station | selling_price_inr | is_available |
|---|---|---|---:|---|
| D001 | Chicken Biryani | Biryani Station | 180 | true |
| D002 | Paneer Biryani | Biryani Station | 160 | true |
| D003 | Veg Fried Rice | Main Course | 120 | true |
| D004 | Chicken 65 | Starter Station | 150 | true |

### sales

| sale_id | sale_date | dish_id | quantity_sold |
|---|---|---|---:|
| S001 | 2026-12-18 | D001 | 40 |
| S002 | 2026-12-18 | D002 | 20 |
| S003 | 2026-12-19 | D001 | 45 |
| S004 | 2026-12-19 | D003 | 30 |

### ingredients

| ingredient_id | ingredient_name | unit |
|---|---|---|
| I001 | Basmati Rice | kg |
| I002 | Chicken | kg |
| I003 | Paneer | kg |
| I004 | Cooking Oil | litre |

### recipes

| recipe_id | dish_id | ingredient_id | quantity_per_portion | unit |
|---|---|---|---:|---|
| R001 | D001 | I001 | 0.15 | kg |
| R002 | D001 | I002 | 0.12 | kg |
| R003 | D002 | I001 | 0.15 | kg |
| R004 | D002 | I003 | 0.10 | kg |

### inventory

| inventory_id | ingredient_id | available_quantity | unit | last_updated |
|---|---|---:|---|---|
| INV001 | I001 | 20.0 | kg | 2026-12-20 |
| INV002 | I002 | 8.0 | kg | 2026-12-20 |
| INV003 | I003 | 5.0 | kg | 2026-12-20 |
| INV004 | I004 | 15.0 | litre | 2026-12-20 |

## How tables connect

- `sales.dish_id` → `dishes.dish_id`
- `recipes.dish_id` → `dishes.dish_id`
- `recipes.ingredient_id` → `ingredients.ingredient_id`
- `inventory.ingredient_id` → `ingredients.ingredient_id`

## Data relationships

- One dish can have multiple sales records.
- One dish can require multiple ingredients.
- One ingredient can be used in multiple recipes.
- Each ingredient can have an inventory record.

## Data usage in the agent

1. Historical sales data is used to forecast tomorrow's dish demand.
2. Dish information identifies the kitchen station.
3. Recipe information calculates required ingredient quantities.
4. Inventory information identifies ingredient shortages.
5. The agent generates a station-wise kitchen preparation plan.
6. The agent generates a station-wise preparation list to help kitchen staff prepare the required quantities and reduce food waste and stock shortages.

## Dataset Summary

| Dataset | Number of Records |
|---|---:|
| dishes | 5 |
| sales | 450 |
| ingredients | 6 |
| recipes | 11 |
| inventory | 6 |

All datasets are synthetic and created for testing the Kitchen Prep Forecast Agent.
