# E-commerce Funnel Analysis

A small, reproducible funnel study using synthetic sessions. It compares product views, cart additions, checkout starts, and purchases by device and acquisition source. No tracking or personal data is collected.

## Run
```bash
python -m pip install -r requirements.txt
python src/analyze.py
```

The script generates session-level synthetic data and exports funnel tables and a chart to `outputs/`.

## Definitions
Each stage is a binary indicator and later stages are constrained to occur only after earlier stages. Stage conversion is the number reaching a stage divided by sessions reaching the preceding stage. Results are illustrative; real funnel analysis should validate event definitions, consent, attribution windows, and sample sizes.
