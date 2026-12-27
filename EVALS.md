# Kitchen Prep Forecast Agent — Evaluation Report

## Summary

- Total scripted conversations: 20
- Passed: 20
- Failed: 0
- Pass rate: 100%

## Evaluation Coverage

1. Restaurant record lookup
2. Demand forecasting
3. Ingredient calculations
4. Inventory and shortage checks
5. Station-wise preparation lists
6. Calendar event signals
7. Human approval for messages
8. Human approval for purchase requests
9. Small-talk fallback response

## Result

All 20 scripted conversations passed successfully.

The offline evaluation model uses deterministic routing to make tool selection reproducible. Risky actions remain protected by the human approval workflow.

Run evaluations using:

```powershell
.\.venv\Scripts\python.exe evals\run_evals.py