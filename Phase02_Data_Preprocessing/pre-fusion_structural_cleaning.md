## 1. Pre-Fusion Structural Cleaning

### Goal

Prepare individual raw datasets for safe and meaningful fusion by ensuring structural consistency, valid data types, and reliable join keys, **without performing any modelling-oriented cleaning or feature engineering**.

At this stage, cleaning is intentionally limited to operations required to make the datasets *joinable*, rather than *model-ready*.

---

### 1.1 Overview of Raw Datasets

Two raw datasets are used prior to fusion:

* **Nutrient dataset**
  Contains time-dependent environmental sensor readings (e.g., pH, EC, TDS, temperature, light, humidity) collected at the **replicate level** across multiple days.

* **Harvest (Plant) dataset**
  Contains plant-level morphological and yield measurements recorded at harvest, including both **initial (seedling)** and **final (harvest)** attributes.

These datasets differ in both **granularity** and **temporal structure**, requiring careful preparation before fusion.

---

### 1.2 Scope of Pre-Fusion Cleaning

Pre-fusion structural cleaning was applied **separately** to each dataset and limited to the following operations:

* Standardisation of column names for consistency and reproducibility
* Validation and enforcement of correct data types
* Removal of exact duplicate rows
* Removal of rows with missing fusion keys
* Resolution of structurally invalid values (e.g., malformed numeric entries)

No imputation, normalisation, discretisation, feature engineering, or outlier handling was performed at this stage.

---

### 1.3 Nutrient Dataset Structural Cleaning

For the Nutrient dataset, the following steps were applied:

* Column names were standardised (lowercase, underscores, no special characters).
* Key identifiers (`experiment`, `treatment`, `replicate`, `date`) were validated and enforced as non-null.
* Data types were corrected to ensure numeric sensor readings and datetime timestamps.
* Exact duplicate rows were removed.
* Intra-day time information was excluded, as aggregation is performed at the day level.

Missing sensor values were intentionally retained, as they are addressed implicitly during temporal aggregation in the fusion step.

---

### 1.4 Harvest Dataset Structural Cleaning

For the Harvest dataset, the following steps were applied:

* Column names were standardised for consistency with the Nutrient dataset.
* Plant identifiers and fusion keys (`experiment`, `treatment`, `replicate`, `plant_no`) were validated and enforced as non-null.
* Initial (seedling) and final (harvest) measurements were explicitly separated using semantic prefixes (`init_` and `final_`).
* Malformed numeric entries (e.g., measurements recorded as paired values such as “24×27”) were converted into numeric form using deterministic rules.
* All measurement columns were coerced to numeric types where applicable, with invalid values preserved as missing (`NaN`).

Missing initial measurements were preserved at this stage to be handled during post-fusion analytical cleaning.

---

### 1.5 Pre-Fusion Cleaning Assumptions

The following assumptions underlie the pre-fusion cleaning process:

1. Rows lacking valid fusion keys cannot be meaningfully joined and are therefore excluded.
2. Structurally invalid numeric values must be resolved before fusion to prevent aggregation errors.
3. Missing values should be preserved until contextual information becomes available after fusion.

---

### 1.6 Outcome of Pre-Fusion Structural Cleaning

After pre-fusion structural cleaning:

* Both datasets are **join-ready** but not yet model-ready.
* Fusion keys are consistent and complete.
* Data types are validated and safe for aggregation.
* No analytical bias has been introduced.

This controlled approach ensures that subsequent fusion and analytical steps are performed on structurally reliable data.
