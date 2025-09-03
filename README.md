# Telehealth Sentiment Analysis (Educational, Synthetic)

This project demonstrates how to turn unstructured comments about telehealth into communication insights using **transparent, lightweight methods**. It ships with a **fully synthetic** dataset and reproducible scripts.

## Quickstart
```bash
cd telehealth-sentiment-analysis
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/run_analysis.py
# Charts will be saved to charts/
```

## Re-generate the dataset (optional)
```bash
make data
```

## Re-run analysis and export charts
```bash
make charts
```

## File Map
- `data/telehealth_reviews.csv` — synthetic dataset (reproducible via `scripts/generate_synthetic_data.py`)
- `notebooks/analysis.ipynb` — step-by-step notebook
- `scripts/run_analysis.py` — script version that saves charts
- `scripts/generate_synthetic_data.py` — reproducible dataset generator
- `charts/` — output figures
- `reports/telehealth_brief.md` — communication summary
- `docs/data_dictionary.md` — column definitions
- `docs/ethics_synthetic_data.md` — ethics & privacy notes
- `requirements.txt` — minimal dependencies
- `Makefile` — handy shortcuts

## Methods
- Simple text cleaning and **lexicon-based** sentiment (transparent and explainable).
- Frequency-based keywords to surface themes (e.g., *login issues*, *wait time*, *clear explanations*).
- Visual summaries with matplotlib.

## Notes
- This project **does not** use or expose real patient data.
- All insights are illustrative for learning and portfolio purposes.
- No medical advice or clinical claims are made.
