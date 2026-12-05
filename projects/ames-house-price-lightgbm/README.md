# Ames House Price Prediction with LightGBM

**Course:** CISC7204 Data Science and Data Visualization · Semester Project, Class E – Team 04
**My role:** Team Reporter

## Research Question

How does a refined LightGBM model compare with strong regression references
on the same data and the same folds?

## Dataset

Ames, Iowa residential sale prices, 2006–2010.

- 1,460 labelled training sales, 81 columns
- 1,459 test rows, 80 columns
- 79 features used in the modelling pipeline
- Target: `log1p(SalePrice)`; predictions are restored to USD prices with `expm1`

## Methods

- Feature engineering: row-by-row house features and rich-house features
- Fold-specific preprocessing; learned encodings and statistics stay inside training folds
- Compare model families: linear models, SVR and LightGBM candidates
- Staged LightGBM parameter search with fold-local training and early stopping
- Model selection by full-data five-fold out-of-fold (OOF) error
- Interpretation: gain importance, permutation importance and TreeSHAP

## Results

| Metric | Value |
| --- | --- |
| Mean five-fold log RMSE | **0.12473** |
| Pooled OOF RMSE | 0.12568 |
| Lower than LightGBM baseline (0.13554) | **7.97%** |
| Lower than linear regression (0.13935) | **10.49%** |

### Error diagnostics

- Highest-price quartile MAE: **$24,995**
- Reused 20% split MAE: $15,350; R²: 0.90082

These are development diagnostics. No independent external test result is
available yet; external validation remains an open follow-up.

## Model Interpretation

TreeSHAP is run on the first 300 test rows of the full-data selected model.
Feature contributions plus the baseline equal the predicted log price.
`QualityTotalSF` ranks as the most important feature. Contributions describe
model behaviour, not a causal market effect.

## Repository Structure

```
ames-house-price-lightgbm/
├── notebooks/
│   ├── eda_and_features.ipynb            # Schema checks, missingness, distributions, features
│   └── model_comparison_and_conclusion.ipynb
├── figures/
│   ├── data_checks.png                   # Input validation before modelling
│   ├── target_distribution.png           # SalePrice before / after log transform
│   ├── price_group_errors.png            # OOF error by price quartile
│   └── treeshap_summary.png              # TreeSHAP feature contributions
└── outputs/
    ├── experiment_summary.json
    ├── final_findings.md
    ├── all_model_comparison.csv
    ├── final_treeshap_importance.csv
    ├── holdout_comparison.csv
    ├── gain_importance.csv
    ├── permutation_importance.csv
    └── price_group_errors.csv
```

## Team Project Links

- Repository: https://github.com/niejingxian57-blip/CISC7204-Class-E-Team-04
- Demo video: https://youtu.be/j8Phahu1J94

## My Contribution

As Team Reporter I:

- Helped draft the team project proposal
- Prepared the introductory script and the photo slide for the presentation
- Integrated the classroom presentation materials into the final deck

My key learning from the project: **pair each visual claim with its result and
its evaluation scope.**
