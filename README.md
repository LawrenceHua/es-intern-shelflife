# ShelfLife — Demand Forecasting & Waste Prediction

Build ML forecasting models on 596K rows of real grocery store data to predict demand and reduce waste.

## Team: [Your Team Name]
| Name | Role | GitHub |
|------|------|--------|
| | Team Lead | |
| | Data Science | |
| | Dashboard/Frontend | |
| | Data Engineering | |
| | Data Science | |

## What This Does
Input historical grocery data → Get predictions for:
- **Demand forecast** (next 7-30 days) using Prophet + LSTM
- **Waste risk alerts** (current stock vs demand vs shelf life)
- **Markdown pricing** (optimal discount to sell before expiration)
- **Restock recommendations** (what to order and when)

## Baseline Code (from production platform)
- `forecast.py` — Existing exponential smoothing model
- `Validated_Finalized_Grocery_Data.csv` — **596,157 rows** of real hourly grocery data (135+ produce types, 4 years)
- `produce_database.json` — 100+ produce types with shelf life data
- Store inventory API routes

## Architecture
```
596K rows → Preprocessing → Prophet Model ──→ Demand Forecast
                          → LSTM Model   ──→ (compare both)
                          → Waste Engine ──→ Risk Alerts
                          → Markdown Opt ──→ Pricing
                                    ↓
                          Streamlit Dashboard
                          (charts, filters, what-if scenarios)
```

## Tech Stack
- **Dashboard:** Python + Streamlit
- **ML:** Prophet + PyTorch (LSTM) + scikit-learn
- **Data:** Pandas + Plotly
- **Dataset:** 596,157 rows of real grocery data (NOT synthetic)
- **AI Tools:** GitHub Copilot, Cursor

## What You Build (Weeks 5-10)
1. Prophet-based demand forecasting (replace exponential smoothing)
2. LSTM neural network forecaster (compare to Prophet)
3. Waste prediction engine (stock - demand - shelf_life = risk)
4. Markdown pricing optimizer (optimal discount %)
5. Restock recommendation engine
6. Interactive Streamlit dashboard with filters
7. Seasonal pattern detector (holidays, weekends)
8. Model accuracy tracker (forecast vs actual)

## Quick Start
```bash
git clone https://github.com/LawrenceHua/es-intern-shelflife.git
cd es-intern-shelflife
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
