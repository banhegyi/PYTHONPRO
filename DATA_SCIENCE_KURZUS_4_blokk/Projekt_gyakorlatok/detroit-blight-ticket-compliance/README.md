# Detroit Blight Ticket Compliance Prediction

## Project Overview
This project predicts whether a municipal blight ticket in Detroit will be paid on time.
The goal was to build an end-to-end data science pipeline while carefully avoiding data leakage.

## Dataset
Public Detroit Blight Ticket dataset:
- train.csv
- address.csv
- latlons.csv

(Data files are not included in this repository.)

## Key Steps
- Data cleaning & merging
- Leakage detection and removal
- Feature engineering (dates, money, prior violations, geo features)
- Preprocessing pipeline (scaling + encoding)
- Model comparison:
  - Logistic Regression
  - Random Forest
  - Gradient Boosting

## Evaluation
Main metric: ROC AUC

| Model | ROC AUC |
|------|--------|
| Logistic Regression | 0.81 |
| Random Forest | 0.82 |
| Gradient Boosting | **0.83** |

## PCA Analysis
PCA was applied on aggregated violation code statistics to explore hidden compliance patterns
and reduce high-dimensional categorical complexity for visualization.

## Conclusion
The Gradient Boosting model achieved an AUC of ~0.83, exceeding the required 0.75 threshold.
The project demonstrates strong attention to data leakage, feature engineering, and model evaluation.
