# ShelfLife — Demand Forecasting & Waste Prediction

An ML-powered dashboard that predicts grocery store demand and identifies waste risk.

## Team: [Your Team Name]
| Name | Role | GitHub |
|------|------|--------|
| | Team Lead | |
| | Data Science | |
| | Frontend/Dashboard | |
| | Data Engineering | |
| | Data Science | |

## What This Does
Input historical grocery data → Get predictions for:
- Demand forecast (next 7-30 days)
- Shelf life remaining per item
- Waste risk alerts
- Restock recommendations

## Tech Stack
- **Dashboard:** Python + Streamlit
- **ML:** scikit-learn + Prophet
- **Data:** Pandas + Plotly
- **AI Tools:** GitHub Copilot, Cursor

## Quick Start
```bash
git clone https://github.com/LawrenceHua/es-intern-shelflife.git
cd es-intern-shelflife
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Project Structure
```
es-intern-shelflife/
├── app.py                  # Streamlit dashboard
├── models/
│   ├── forecaster.py       # Demand forecasting model
│   └── waste_predictor.py  # Waste risk prediction
├── data/
│   ├── generate_data.py    # Generate synthetic grocery data
│   └── sample_data.csv     # Sample dataset
├── utils/
│   └── preprocessing.py    # Data cleaning utilities
├── tests/
│   └── test_models.py
├── requirements.txt
└── README.md
```
