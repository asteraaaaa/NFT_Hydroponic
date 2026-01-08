## Regression Experiment Plan (CSC4600-style) 🧪📈

# 1) Research Question (Regression)

**RQ-R1:** *How accurately can final yield be predicted using environmental summaries available at Day 7 and Day 14, and does adding early biomass context improve accuracy?*

---

# 2) Experimental Units

## 2.1 Dataset Versions (Information Timing)

* **V1**: Day1–7 env means
* **V1+**: V1 + biomass descriptor
* **V2**: Day1–14 env means
* **V2+**: V2 + biomass descriptor
* **V3**: Day7 + Day14 means + std (variability)
* **V3+**: V3 + biomass descriptor

## 2.2 Train–Test Splits

* **S1:** 70/30 (seed fixed)
* **S2:** 80/20 (same seed)

---

# 3) Regression Models (≥5, different families)

Minimum set (clean coverage):

| Family             | Model                                     | Why it’s here                                                                |
|--------------------|-------------------------------------------|------------------------------------------------------------------------------|
| Classical (linear) | **Ridge Regression**                      | baseline linear + handles multicollinearity                                  |
| Distance-based     | **KNN Regressor**                         | non-parametric, captures local patterns                                      |
| Kernel-based       | **SVR (RBF)**                             | strong non-linear regressor for small datasets                               |
| Tree-based         | **Random Forest Regressor**               | robust, non-linear, feature importance                                       |
| Boosting           | **XGBoost / Gradient Boosting Regressor** | often strong on tabular data                                                 |
| Neural             | **MLPRegressor**                          | deep-learning category requirement for supervised tasks (regression version) |

That’s **6 models** (safe).

---

# 4) Preprocessing Policy (Regression-appropriate, fair)

To avoid “model unfairness” (e.g., SVR needs scaling, RF doesn’t), do this **inside pipelines**:

### Numeric Scaling

* For **Ridge, SVR, KNN, MLP**: StandardScaler ✅
* For **RF / GBM / XGB**: no scaling needed ✅ (but allowed harmlessly)

### Missing Values

* Base versions (V1/V2/V3): should have none (env complete)
* “+” versions: since you filtered to complete biomass rows → no imputation needed
* If any remaining NaNs exist: use **SimpleImputer(strategy="median")** inside pipeline

---

# 5) Metrics (Regression)

Report at least:

* **MAE** (interpretability in grams / yield units)
* **RMSE** (penalizes large errors)
* **R²** (explained variance)

Optional (nice):

* **MAPE** (only if target never near 0)

---

# 6) Experiment Variations (what changes + why)

You need **distinct experiments** (not just different models). Here are 5 clean ones:

## E1 — Timing Effect (Day 7 vs Day 14)

* Compare: **V1 vs V2**
* Purpose: Does more exposure time improve prediction?

## E2 — Biomass Value Add

* Compare: **V1 vs V1+** and **V2 vs V2+**
* Purpose: Does early plant state improve yield prediction?

## E3 — Variability Matters

* Compare: **V2 vs V3**
* Purpose: Do dynamics (std dev) help beyond means?

## E4 — Robustness to Split Ratio

* Compare: **S1 (70/30) vs S2 (80/20)** for best 2 versions
* Purpose: Do conclusions hold with different data availability?

## E5 — Baseline vs Tuned

* Compare: default parameters vs tuned parameters
* Purpose: Show that you understand optimisation impact (required vibe)

---

# 7) Hyperparameter Tuning Plan

Use **RandomizedSearchCV** (fast) or **GridSearchCV** (small grids).
Keep CV folds modest (e.g., **5-fold CV**) due to dataset size (216).

Suggested tuning ranges:

### Ridge

* alpha: [0.01, 0.1, 1, 10, 100]

### KNN Regressor

* n_neighbors: 3–25
* weights: ["uniform", "distance"]
* p: [1, 2] (Manhattan vs Euclidean)

### SVR (RBF)

* C: [0.1, 1, 10, 100]
* gamma: ["scale", "auto"] + maybe [0.01, 0.1]
* epsilon: [0.01, 0.1, 0.2]

### Random Forest

* n_estimators: 200–1000
* max_depth: [None, 5, 10, 20]
* min_samples_split: [2, 5, 10]
* min_samples_leaf: [1, 2, 4]

### Gradient Boosting / XGBoost

* n_estimators: 200–1000
* learning_rate: [0.01, 0.05, 0.1]
* max_depth: [2–8]
* subsample: [0.6–1.0]
* (XGB) colsample_bytree: [0.6–1.0]

### MLPRegressor

* hidden_layer_sizes: [(64,), (128,), (64,32)]
* alpha (L2): [1e-5, 1e-4, 1e-3]
* learning_rate_init: [0.001, 0.01]
* max_iter: 2000

---

# 8) Explainability (XAI) Requirement

For the **top 2 best-performing model+version setups**:

### Model-based importance

* RF / Boosting: **feature importance** (built-in)

### SHAP

* Tree models: **SHAP TreeExplainer**
* SVR / MLP / KNN: **SHAP KernelExplainer** (slower; use small sample)

Also include:

* **Permutation importance** (model-agnostic, good backup)

---

# 9) Output Tables You Must Produce

## 9.1 Main Results Table (per version + split)

Columns:

* Version, Split, Model, Tuned?(Y/N), MAE, RMSE, R²

## 9.2 “Experiment Comparison” Table (interpretation)

Columns:

* Experiment (E1–E5), Compared versions, Winner, Why (remember: interpretation marks)

---

# 10) Recommended Execution Order (fast + clean)

1. Run **all models default** on **V1, V2, V3** with both splits
2. Identify top 2–3 models
3. Tune those top models on best versions (CV)
4. Add “+” versions (V1+, V2+, V3+) for the best-performing families
5. Do SHAP + plots for top 2 final setups

---

## Experiment Plan Table

| Exp | Goal             | Versions             | Split          | Models | Tuning       | Metrics       | XAI             |
|-----|------------------|----------------------|----------------|--------|--------------|---------------|-----------------|
| E1  | Timing effect    | V1 vs V2             | 70/30 + 80/20  | all 6  | best 2 tuned | MAE, RMSE, R² | top 2 setups    |
| E2  | Biomass add      | V1 vs V1+, V2 vs V2+ | 70/30          | top 4  | tuned        | MAE, RMSE, R² | best setup      |
| E3  | Variability      | V2 vs V3             | 80/20          | all 6  | best 2 tuned | MAE, RMSE, R² | top setup       |
| E4  | Split robustness | best version         | 70/30 vs 80/20 | top 3  | tuned        | MAE, RMSE, R² | —               |
| E5  | Default vs tuned | best version         | 80/20          | top 2  | tuned        | MAE, RMSE, R² | SHAP + perm imp |
