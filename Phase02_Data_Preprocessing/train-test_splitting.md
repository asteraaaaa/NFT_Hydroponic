## 5. Train–Test Splitting

### Goal

Evaluate model generalisation performance by separating data into training and testing subsets using **multiple split ratios**, while preventing information leakage and ensuring fair comparison across dataset versions.

---

### 5.1 Rationale for Data Splitting

Predictive models must be evaluated on data that were **not used during training** to provide an unbiased estimate of performance. Train–test splitting simulates this real-world scenario by reserving a portion of the data for evaluation only.

To assess the **robustness and stability** of model performance, two commonly used split ratios are applied:

* **70/30 split** — larger test set for more conservative evaluation
* **80/20 split** — larger training set for improved model learning

Using both ratios allows observation of whether model conclusions are sensitive to the amount of training data available.

---

### 5.2 Splitting Strategy

The dataset is split **after dataset version preparation**, not before.
Each dataset version (V1, V1+, V2, V2+, V3, V3+) is split **independently** using the same splitting logic.

Key principles applied:

* Splitting is performed at the **plant level** (one row = one plant).
* No rows appear in both training and testing sets.
* The target variable is not used to influence the split for regression tasks.
* Random seeds are fixed to ensure reproducibility and fair comparison.

---

### 5.3 Split Ratios

Two train–test configurations are applied to each dataset version:

* **70% training / 30% testing**
* **80% training / 20% testing**

This results in multiple evaluation scenarios per dataset version, enabling analysis of performance consistency across different data availability conditions.

---

### 5.4 Handling of Dataset Variants

Each dataset version is treated as an independent experimental unit:

* Splits are applied **after** version-specific row filtering.
* No data from one version are reused or leaked into another.
* Models trained on different versions are compared only through their respective test sets.

This ensures that performance differences reflect **information availability and dataset design**, rather than artefacts of the splitting process.

---

### 5.5 Reproducibility and Fairness

To maintain reproducibility:

* A fixed random seed is used for all splits.
* The same seed is applied consistently across versions and split ratios.
* Train–test indices are generated deterministically.

This guarantees that differences in model performance are attributable to dataset composition and modelling choices, not random variation in data partitioning.

---

### 5.6 Output 

The output of this step is a collection of training and testing subsets for each dataset version and split ratio. These subsets form the basis for all subsequent modelling and experimental evaluation.

No preprocessing steps such as scaling, discretisation, balancing, or feature selection are applied during splitting.
