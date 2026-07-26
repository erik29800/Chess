# Chess Game Outcome Prediction

Machine learning project for predicting chess game outcomes from White's perspective using Chess.com Titled Tuesday tournament data.

The task is formulated as a multiclass classification problem:

- `0` - White loses
- `1` - Draw
- `2` - White wins

---

## Project Structure
```text
.
├── data
│   ├── matches.xlsx
│   ├── players.xlsx
│   └── player_stats.xlsx
│
├── experiments
│   └── chess-outcome-predictions.ipynb
│
├── models
│   └── xgb_model.pkl
│
└── src
    └── data_collection.py
```
## Dataset

Data was collected from the public Chess.com PubAPI using:

- Titled Tuesday Blitz - February 10, 2026
- Titled Tuesday Blitz - March 10, 2026

The data collection pipeline retrieves:

- chess games
- player profiles
- player statistics

Generated datasets:

| File | Description |
|---|---|
| `matches.xlsx` | Game-level data including ratings and results |
| `players.xlsx` | Player profile information |
| `player_stats.xlsx` | Player rating statistics |

---

## Feature Engineering

The final model uses only information available before the game:

- White rating
- Black rating
- Rating difference
- Average rating

Player profiles and statistics were not used because they represent the latest available player state and could introduce temporal leakage.

PGN data was also excluded because it contains information from the game itself. However, previous-round PGN features could be valuable in a future version.

---

## Modeling

Models evaluated:

- Always White Wins (baseline)
- Higher Rated Player Wins (baseline)
- Logistic Regression
- Random Forest
- XGBoost

Evaluation metrics:

- Macro F1 score (primary metric)
- Accuracy
- ROC-AUC
- Per-class precision/recall/F1
- Confusion matrix

---

## Validation Strategy

A time-based split was used:

Training:
- February 2026 tournament

Testing:
- March 2026 tournament

This approach better represents the real-world scenario of predicting future games.

---

## Final Model

XGBoost was selected as the final model.

Although Logistic Regression achieved a higher overall F1 score, it failed to predict the Draw class. XGBoost provided a better balance across all three outcome classes.

Hyperparameter optimization was also tested, but the tuned model did not improve performance on the unseen tournament data.

The final trained model is saved:
```
models/xgb_model.pkl
```

---

## Model Interpretation

SHAP analysis showed that:

- `rating_diff` is the most important feature
- the model primarily relies on player strength differences
- higher-rated players have a higher probability of winning

The results are consistent with chess rating systems, where rating already captures significant historical performance information.

---

## Future Improvements

With more time, I would explore:

- historical player features before tournaments
- tournament-state features from previous rounds
- PGN-based behavioral features
- class weighting for better draw prediction
- larger multi-season datasets

---

## Running the Project

Install dependencies:
```
pip install -r requirements.txt
```

Collect data (optional, xls are stored under data folder):
```
python src/data_collection.py
```

Run the experiment:
```
experiments/chess-outcome-predictions.ipynb
```

The notebook contains the full pipeline:

- EDA
- feature engineering
- model training
- evaluation
- SHAP interpretation
- model export