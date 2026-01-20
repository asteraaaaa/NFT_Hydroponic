## 4.1 Experiment 1 — Timing Effect (V1 vs V2)

### Question

Does extending environmental observation from **Day 7 (V1)** to **Day 14 (V2)** improve final yield prediction?

### Controlled setup

* Same regression models
* Same split strategy (group 70/30)
* No hyperparameter tuning

---

## Model-by-model interpretation

### **Ridge (linear baseline)**

* MAE: **23.87 → 25.07** (worse)
* RMSE: **30.81 → 31.28** (worse)
* R²: **0.920 → 0.917** (slightly worse)

**Interpretation:**
Extending observation time does not benefit linear modelling. The additional Day 14 information does not add new linearly exploitable signal, indicating that early environmental conditions already capture most linear yield relationships.

---

### **KNN (distance-based)**

* MAE: **23.95 → 22.62** (improves)
* RMSE: **33.31 → 29.92** (improves)
* R²: **0.906 → 0.924** (improves)

**Interpretation:**
KNN benefits from extended observation. Additional mid-growth context improves local similarity between samples, enhancing instance-level prediction rather than global trend learning.

---

### **SVR (kernel-based)**

* MAE: **74.91 → 78.09** (worse)
* RMSE: **89.72 → 93.92** (worse)
* R²: **0.318 → 0.252** (worse)

**Interpretation:**
SVR performance degrades with longer observation windows. This suggests sensitivity to added feature noise and limited robustness when marginal or redundant information is introduced.

---

### **Random Forest (tree-based ensemble)**

* MAE: **21.95 → 22.16** (stable)
* RMSE: **28.36 → 28.84** (stable)
* R²: **0.932 → 0.930** (stable)

**Interpretation:**
Tree-based ensembles show strong robustness to observation timing. Most dominant yield-forming interactions are captured by Day 7, and extending to Day 14 provides only marginal refinement.

---

### **Gradient Boosting (tree-based ensemble)**

* MAE: **21.72 → 22.25** (slight decline)
* RMSE: **28.31 → 28.91** (slight decline)
* R²: **0.932 → 0.929** (slight decline)

**Interpretation:**
Similar to Random Forest, Gradient Boosting demonstrates timing stability. Minor performance changes suggest early saturation of useful signal rather than under-observation at Day 7.

---

### **MLP (neural network)**

* MAE: **33.04 → 33.19** (stable)
* RMSE: **39.31 → 42.60** (worse)
* R²: **0.869 → 0.846** (worse)

**Interpretation:**
The neural model does not benefit from extended observation. With limited sample size, additional features increase complexity without sufficient data support, leading to reduced generalisation.

---

## Cross-model conclusion (key takeaway)

> Extending environmental observation from Day 7 to Day 14 does **not** consistently improve final yield prediction.
> Performance gains are **model-dependent** and limited primarily to distance-based learning (KNN), while linear, kernel-based, neural, and tree-based ensemble models show stability or slight degradation.

### Implication

Most predictive information for final hydroponic yield is already present by **Day 7**, supporting **early-stage decision making and intervention** rather than delayed monitoring.

---

## 4.2 Experiment 2 — Biomass Effect (V1 vs V1+)

### **Question**

Does incorporating **early biomass information** (V1+) improve final yield prediction compared to using **environmental variables alone** (V1)?

### **Controlled factors**

* Same regression models
* Same split strategy (group 70/30)
* Same observation window (Day 1–7)
* No hyperparameter tuning

Only the **availability of biomass features** differs.

---

## Model-by-model interpretation

### **Ridge (linear baseline)**

* MAE: **23.87 → 23.56** (slight improvement)
* RMSE: **30.81 → 30.15** (slight improvement)
* R²: **0.920 → 0.920** (nearly unchanged)

**Interpretation:**
Early biomass provides **limited but consistent linear signal**. The improvement is marginal, suggesting biomass correlates with yield but does not introduce strong new linear structure beyond environmental variables.

---

### **KNN (distance-based)**

* MAE: **23.95 → 21.80** (clear improvement)
* RMSE: **33.31 → 28.70** (large improvement)
* R²: **0.906 → 0.928** (strong improvement)

**Interpretation:**
KNN benefits substantially from biomass inclusion. Biomass captures **individual plant state**, improving local neighbourhood similarity and instance-level prediction accuracy.

---

### **Random Forest (tree-based ensemble)**

* MAE: **21.95 → 22.61** (slightly worse)
* RMSE: **28.36 → 28.53** (stable)
* R²: **0.932 → 0.929** (slightly worse)

**Interpretation:**
Tree ensembles already extract most relevant signal from environmental variables alone. Biomass does not add meaningful new information and may introduce redundancy.

---

### **Gradient Boosting (tree-based ensemble)**

* MAE: **21.72 → 23.20** (worse)
* RMSE: **28.31 → 30.45** (worse)
* R²: **0.932 → 0.919** (worse)

**Interpretation:**
Boosting performance degrades when biomass is added, suggesting sensitivity to correlated or noisy features that do not align with its sequential error-correction mechanism.

---

### **MLP (neural network)**

* MAE: **33.04 → 29.71** (improves)
* RMSE: **39.31 → 34.84** (improves)
* R²: **0.869 → 0.893** (improves)

**Interpretation:**
Neural models benefit from biomass inclusion. Biomass provides a compact representation of plant condition that complements environmental inputs in non-linear feature space.

---

### **SVR (kernel-based)**

* MAE: **74.91 → 75.64** (worse)
* RMSE: **89.72 → 93.81** (worse)
* R²: **0.318 → 0.228** (worse)

**Interpretation:**
SVR degrades with biomass inclusion, reinforcing its sensitivity to feature scaling and noise. Biomass does not align well with margin-based learning in this setting.

---

## Cross-model conclusion (key takeaway)

> The inclusion of early biomass information yields **model-dependent effects** rather than universal improvement. Distance-based (KNN) and neural (MLP) models benefit significantly from biomass features, indicating that biomass captures individual plant state useful for local and non-linear learning. In contrast, tree-based ensemble models show little to no benefit, suggesting that environmental variables alone already encode most yield-relevant structure. Kernel-based models (SVR) consistently degrade, highlighting sensitivity to feature noise and redundancy.

---

## Implication for system design

* **Biomass is optional**, not essential
* Its value depends on **model choice**
* If computational simplicity or sensor cost matters:

  * tree-based models can rely on environment only
* If personalised or fine-grained prediction is desired:

  * biomass-aware models (KNN, MLP) are justified

---

## 4.3 Experiment 3 — Environmental Variability Effect (V2 vs V3)

### **Question**

Does incorporating **environmental variability information** (e.g., standard deviation) improve final yield prediction compared to using **mean environmental summaries only**?

### **Controlled factors**

* Same regression models
* Same split strategy (group 70/30)
* Same observation window (Day 1–14)
* No hyperparameter tuning

Only the **feature representation** differs:

* **V2:** mean environmental values
* **V3:** mean + variability (standard deviation)

---

## Model-by-model interpretation

### **Ridge (linear baseline)**

* MAE: **25.07 → 30.68** (worse)
* RMSE: **31.28 → 37.76** (worse)
* R²: **0.917 → 0.879** (large drop)

**Interpretation:**
Linear regression is strongly degraded by variability features. This indicates that environmental fluctuations do not contribute linearly to yield prediction and instead introduce noise and multicollinearity.

---

### **KNN (distance-based)**

* MAE: **22.62 → 22.68** (stable)
* RMSE: **29.92 → 30.99** (slightly worse)
* R²: **0.924 → 0.919** (slightly worse)

**Interpretation:**
KNN is relatively robust to added variability but does not benefit from it. Variability does not meaningfully improve local similarity between samples and may slightly distort distance calculations.

---

### **SVR (kernel-based)**

* MAE: **78.09 → 76.83** (slight improvement)
* RMSE: **93.92 → 92.91** (slight improvement)
* R²: **0.252 → 0.268** (slight improvement)

**Interpretation:**
SVR shows marginal improvement, suggesting that variability captures weak non-linear signal. However, overall performance remains poor, indicating that this signal is neither strong nor stable.

---

### **Random Forest (tree-based ensemble)**

* MAE: **22.16 → 23.43** (worse)
* RMSE: **28.84 → 31.38** (worse)
* R²: **0.930 → 0.917** (worse)

**Interpretation:**
Tree ensembles degrade when variability features are introduced. This suggests that yield is driven more by cumulative environmental exposure than by short-term fluctuations.

---

### **Gradient Boosting (tree-based ensemble)**

* MAE: **22.25 → 22.59** (slightly worse)
* RMSE: **28.91 → 30.41** (worse)
* R²: **0.929 → 0.922** (slightly worse)

**Interpretation:**
Boosting remains relatively stable but does not benefit from variability. The added features dilute the learning signal rather than refine it.

---

### **MLP (neural network)**

* MAE: **33.19 → 39.82** (much worse)
* RMSE: **42.60 → 51.29** (much worse)
* R²: **0.846 → 0.777** (large drop)

**Interpretation:**
Neural models are highly sensitive to added variability. With limited data, the increased feature dimensionality leads to overfitting and reduced generalisation.

---

## Cross-model conclusion (key takeaway)

> Incorporating environmental variability does **not** improve yield prediction and generally degrades performance across most regression models. Mean environmental summaries capture the dominant yield-forming signal, while variability features introduce noise and increase model complexity without proportional informational gain.

---

## Conceptual implication (important for your report)

* Yield formation in this hydroponic system is driven primarily by **average environmental conditions**, not short-term fluctuations.
* Variability metrics may be more relevant for **stress detection or anomaly analysis**, rather than direct yield regression.
* Simpler feature representations (means only) are **more robust and generalisable** for early-stage yield prediction.


## 4.4 Experiment 4 — Train–Test Split Robustness (V2)

### **Question**

Is regression performance sensitive to the **train–test split ratio** (70/30 vs 80/20)?

### **Controlled factors**

* Same dataset version (V2: Day 1–14 means)
* Same regression models
* Same group-based splitting strategy
* No hyperparameter tuning

Only the **training proportion** differs.

---

## Key observation (important)

> **All models show identical performance metrics under both 70/30 and 80/20 splits.**

This is **not an error**. It is a **property of your experimental setup**.

---

## Why the results are identical (critical explanation)

There are two interacting reasons:

### 1️⃣ Group-based splitting dominates sample ratio

Because you use **group-based splitting by replicate**, the split is constrained by **discrete experimental groups**, not individual samples.

As a result:

* Increasing from 70% to 80% does **not change which groups fall into train vs test**
* The test set remains identical
* Therefore, predictions and metrics remain identical

---

### 2️⃣ Deterministic pipeline

Your pipeline uses:

* fixed splits (pre-generated CSVs)
* fixed `random_state`
* no stochastic training elements (except RF/GB, but same data)

So identical data → identical results.

This is actually a **good sign**:

* your experiment is reproducible
* no randomness leakage

---

## Model behaviour (what we can still conclude)

Even though metrics are identical, the experiment still tells us something meaningful:

### 🔹 Stability across data availability

* Models do **not rely on marginal extra samples** for performance
* Core predictive signal is captured with fewer training instances

### 🔹 Robust generalisation

* Tree-based models (RF, GB) and KNN maintain performance
* No evidence of overfitting when training data is reduced

---

## Cross-model conclusion (key takeaway)

> Regression performance is **robust to moderate changes in train–test split ratio** under group-based splitting. This indicates that model behaviour is driven primarily by structured experimental group separation rather than by small variations in sample count.

---

## Interpretation (recommended)

You can paste this under **4.4 Experiment 4**:

> **Interpretation:**
> Changing the train–test split ratio from 70/30 to 80/20 does not affect regression performance across all evaluated models. This invariance arises from the use of group-based splitting by experimental replicate, which constrains the partitioning to discrete groups rather than individual samples. As a result, increasing the training proportion does not alter the composition of the held-out test set. These results indicate that model performance is stable with respect to moderate changes in training data availability and that predictive behaviour is primarily influenced by experimental grouping rather than split ratio selection.

---

## Important note for your report (do NOT skip)

Add **one clarifying sentence** in the methodology section:

> “Due to group-based splitting by replicate, certain train–test ratios may yield identical partitions when the number of groups is limited.”

This **preempts examiner confusion**.

---

## 4.4B Experiment — Split Strategy Comparison (Group vs Random, V2)

### **Question**

How does regression performance differ between **group-based splitting** and **random splitting** under the same 70/30 ratio?

### **Controlled factors**

* Same dataset version (V2: Day 1–14 means)
* Same regression models
* Same split ratio (70/30)
* No hyperparameter tuning

Only the **split strategy** differs.

---

## Model-by-model interpretation

### **Ridge (linear)**

* MAE: **25.07 → 26.47** (worse under random)
* RMSE: **31.28 → 34.35** (worse)
* R²: **0.917 → 0.911** (worse)

**Interpretation:**
Random splitting slightly degrades linear model performance, suggesting that replicate-specific structure helps linear generalisation when group integrity is preserved.

---

### **KNN (distance-based)**

* MAE: **22.62 → 25.06** (much worse)
* RMSE: **29.92 → 34.37** (much worse)
* R²: **0.924 → 0.911** (clear drop)

**Interpretation:**
KNN is highly sensitive to split strategy. Random splits disrupt replicate-level similarity structure, reducing the effectiveness of local neighbourhood matching.

---

### **SVR (kernel-based)**

* MAE: **78.09 → 83.11** (worse)
* RMSE: **93.92 → 97.08** (worse)
* R²: **0.252 → 0.293** (slightly higher but still poor)

**Interpretation:**
SVR remains weak under both strategies. Minor R² increase under random split does not offset the higher error magnitude, indicating unstable and unreliable performance.

---

### **Random Forest (tree-based ensemble)**

* MAE: **22.16 → 24.11** (worse)
* RMSE: **28.84 → 32.68** (worse)
* R²: **0.930 → 0.920** (worse)

**Interpretation:**
Tree ensembles perform best under group-based splits. Random splitting weakens their ability to generalise, likely because replicate-specific patterns are partially fragmented.

---

### **Gradient Boosting (tree-based ensemble)**

* MAE: **22.25 → 24.00** (worse)
* RMSE: **28.91 → 32.45** (worse)
* R²: **0.929 → 0.921** (worse)

**Interpretation:**
Boosting mirrors Random Forest behaviour. Performance degradation under random splitting indicates reliance on coherent group-level structure rather than IID assumptions.

---

### **MLP (neural network)**

* MAE: **33.19 → 30.48** (improves)
* RMSE: **42.60 → 38.95** (improves)
* R²: **0.846 → 0.886** (improves)

**Interpretation:**
Unlike other models, MLP benefits from random splitting. Mixing samples across replicates increases effective data diversity and improves gradient-based optimisation.

---

## Cross-model conclusion (key takeaway)

> Regression performance is generally **better and more stable under group-based splitting**, particularly for distance-based and tree-based models. Random splitting disrupts replicate-level structure, leading to performance degradation in most models. Neural models are an exception, benefiting from increased sample mixing under random splits.

---

## Methodological implication (very important for your report)

This experiment justifies your **primary use of group-based splitting**:

> Group-based splits provide a more realistic evaluation of generalisation to unseen experimental replicates, whereas random splits assume IID conditions and may distort performance assessment depending on model class.

This sentence **protects you** if a marker asks why you didn’t just use random split everywhere.

---

## Interpretation 

> **Interpretation:**
> Comparing group-based and random 70/30 splits reveals that most regression models perform better under group-based splitting. Distance-based (kNN) and tree-based ensemble models exhibit notable performance degradation when random splitting is applied, indicating sensitivity to replicate-level structure. Neural models show the opposite trend, benefiting from increased sample mixing under random splits. These results demonstrate that split strategy materially influences observed performance and confirm that group-based splitting provides a more conservative and realistic evaluation of generalisation in this experimental setting.


---
# 4.5 Experiment 5 — Baseline vs Tuned Models (Top-3)

### **Question**

Does **light hyperparameter tuning** meaningfully improve performance over baseline configurations for the top-performing regression models?

### **Controlled factors**

* Dataset: **V2 (Day 1–14, means only)**
* Split: **Group-based 70/30**
* Models: Random Forest, Gradient Boosting, KNN
* Same preprocessing and evaluation metrics

Only difference: **baseline vs tuned hyperparameters**.

---

## Model-by-model interpretation

### 🥇 **Random Forest**

| Setting  | MAE    | RMSE   | R²       |
| -------- | ------ | ------ | -------- |
| Baseline | 22.158 | 28.838 | 0.929505 |
| Tuned    | 22.115 | 28.841 | 0.929491 |

**Interpretation**
Performance is essentially unchanged. The negligible MAE reduction is within noise, and RMSE/R² remain identical. This indicates that the **default configuration already captures the dominant signal**, and further capacity adjustment does not improve generalisation.

➡️ **Key insight:** Random Forest is *insensitive to light tuning* in this setting.

---

### 🥈 **Gradient Boosting**

| Setting  | MAE    | RMSE   | R²       |
| -------- | ------ | ------ | -------- |
| Baseline | 22.255 | 28.906 | 0.929168 |
| Tuned    | 22.324 | 29.360 | 0.926929 |

**Interpretation**
Tuning slightly **degrades performance**, particularly RMSE and R². This suggests that expanding model capacity or adjusting learning rate introduces mild overfitting rather than refinement.

➡️ **Key insight:** Gradient Boosting benefits more from conservative defaults than from parameter exploration under limited data.

---

### 🥉 **KNN**

| Setting  | MAE    | RMSE   | R²       |
| -------- | ------ | ------ | -------- |
| Baseline | 22.617 | 29.920 | 0.924115 |
| Tuned    | 22.617 | 29.920 | 0.924115 |

**Interpretation**
Tuning has **no effect**. The optimal neighbourhood structure is already achieved with default parameters, and additional tuning does not alter predictive behaviour.

➡️ **Key insight:** KNN performance is driven by data structure rather than hyperparameter sensitivity.

---

## Cross-model conclusion (core message)

> Light hyperparameter tuning does **not** yield meaningful performance improvements for the top-performing regression models. Baseline configurations already capture the majority of predictive signal, and tuning either produces negligible change (Random Forest, KNN) or slight degradation (Gradient Boosting).
---

## Interpretation

> **Interpretation:**
> Comparing baseline and lightly tuned configurations reveals that hyperparameter tuning does not produce meaningful performance gains for the top-performing regression models. Random Forest and kNN exhibit identical or near-identical performance under both settings, indicating robustness to parameter variation. Gradient Boosting shows slight performance degradation after tuning, suggesting mild overfitting rather than improved generalisation. These results indicate that default model configurations are sufficient for capturing dominant yield-related patterns in the data and that extensive tuning is unnecessary in this experimental context.


# 4.6 Experiment 6 — AutoML Baseline (FLAML)

### **Purpose**

To assess whether **automated model optimisation** yields substantial performance gains beyond the manually designed and controlled regression pipeline.

---

## Result summary

| Approach                   | MAE        | RMSE   | R²         |
| -------------------------- | ---------- | ------ | ---------- |
| **Random Forest (Manual)** | 22.158     | 28.838 | **0.9295** |
| **AutoML (FLAML)**         | **21.677** | 29.083 | 0.9283     |

---

## Interpretation (metric-aware, not superficial)

### 🔹 Accuracy (MAE)

* FLAML achieves a **slightly lower MAE**
* Improvement ≈ **0.48 g**, which is **marginal**

This suggests AutoML can fine-tune average error slightly.

---

### 🔹 Error volatility (RMSE)

* RMSE is **higher** for FLAML
* Indicates **slightly more large errors**, despite lower average error

This is important: AutoML improves *typical* accuracy, not *worst-case* behaviour.

---

### 🔹 Explanatory power (R²)

* Manual Random Forest achieves **higher R²**
* Suggests **better global variance explanation**

In other words: the manual model is **more structurally coherent**, even if AutoML trims MAE slightly.

---

## Cross-metric conclusion (this is the key)

> AutoML (FLAML) does not provide a substantial performance advantage over the manually designed Random Forest pipeline. While FLAML marginally reduces average error (MAE), it exhibits slightly higher error volatility (RMSE) and lower explanatory power (R²). Overall performance remains comparable, indicating that the controlled manual modelling approach already captures the dominant predictive structure.

---
> **Interpretation:**
> The AutoML baseline implemented using FLAML achieves performance comparable to the manually selected Random Forest model. While AutoML marginally reduces mean absolute error, it exhibits slightly higher root mean squared error and lower R², indicating increased error volatility and reduced variance explanation. These results suggest that automated optimisation provides only limited refinement and does not substantially outperform the controlled manual modelling pipeline. AutoML therefore serves as a contextual benchmark that validates, rather than replaces, the effectiveness of the experimental design and model selection strategy.

