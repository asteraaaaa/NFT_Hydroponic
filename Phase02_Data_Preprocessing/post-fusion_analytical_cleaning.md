## 3. Post-Fusion Analytical Cleaning

### Goal

Prepare the fused dataset for downstream data mining tasks by addressing missing values, potential outliers, and feature consistency **without introducing modelling bias or altering the original signal**.

This step focuses on **analytical readiness**, not model optimisation. All decisions are designed to be reversible and comparable across dataset versions.

---

### 3.1 Dataset State After Fusion

After the fusion step, the dataset consists of:

* One row per plant (216 rows)
* Plant-level growth and yield attributes
* Aggregated environmental summaries for Day 7 and Day 14
* No structural inconsistencies or malformed values
* No object-typed columns

Environmental features are complete for all plants, while missing values occur only in selected initial (seedling-stage) measurements.

---

### 3.2 Handling Missing Values

#### Observed Pattern

Missing values are present exclusively in the **initial seedling measurements (`init_*`)**, affecting approximately 11–14% of rows. All final harvest measurements and aggregated environmental features are complete.

This missingness is **structural rather than random**, reflecting cases where initial measurements were not recorded rather than sensor or data entry errors.

#### Strategy

* No rows are dropped at this stage.
* Missing values are not imputed indiscriminately.
* The presence of missing `init_*` values is preserved in the base analytical dataset.

Imputation strategies are defined but deferred to dataset versioning, allowing fair comparison between models that:

* exclude initial plant features, and
* incorporate initial plant features with imputation.

This avoids introducing bias before experimental evaluation.

---

### 3.3 Outlier Identification and Policy

#### Observed Pattern

A small number of potential outliers are detected in selected variables, including:

* final plant measurements (e.g., shoot length, root weight)
* environmental summaries (e.g., Day-14 EC and TDS means)

Outlier proportions are low and within plausible biological and environmental ranges.

#### Strategy

* Outliers are **not removed or capped** at this stage.
* Potential outliers are flagged using a consistent statistical rule (e.g., IQR-based detection).
* Decisions on removal, capping, or retention are deferred to controlled dataset version comparisons.

This ensures that outliers are treated as potential information rather than noise by default.

---

### 3.4 Feature Consistency and Sanity Checks

The following consistency checks are applied:

* All numeric measurements are non-negative.
* Logical relationships between variables are respected (e.g., processed shoot weight does not exceed raw shoot weight).
* Units are consistent across features.
* No duplicate or conflicting feature representations remain.

No feature selection or pruning is performed at this stage.

---

### 3.5 Output of Step 3

The output of this step is a **clean analytical base dataset** that:

* Is fully fused and type-safe
* Retains all meaningful features
* Preserves missingness and variability
* Has not been scaled, discretised, balanced, or split

This dataset serves as the **parent dataset** for subsequent dataset version preparation (V1, V2, V3) and experimental comparisons.
