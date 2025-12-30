## 2. Fusion Step

### Goal

Combine multiple raw datasets into a single analytical table suitable for downstream data mining tasks, while preserving the correct semantic and temporal relationships between environmental and plant-level data.

---

### 2.1 Rationale for Fusion

The raw datasets operate at **different granularities**:

* The **Nutrient** dataset contains **time-dependent environmental sensor readings** collected at the **replicate level**.
* The **Harvest (Plant)** dataset contains **plant-level measurements** recorded at harvest.

Due to this granularity mismatch, the datasets cannot be directly joined row-by-row. Temporal aggregation of sensor data is therefore required before fusion.

---

### 2.2 Temporal Aggregation of Nutrient Data

To align environmental conditions with plant growth outcomes, the Nutrient dataset is first aggregated into **summary statistics over predefined growth windows**.

**Aggregation keys**:

* `experiment`
* `treatment`
* `replicate`

**Time windows**:

* **Day 1–7 (D7)**: Early growth stage
* **Day 1–14 (D14)**: Mid-growth stage

These windows were selected to reflect agriculturally meaningful decision points where early interventions may influence final yield.

**Aggregation functions**:

* Mean (primary summary statistic)
* Standard deviation and median (retained for later comparison and feature enrichment)

At this stage, multiple summary statistics are intentionally preserved to allow controlled dataset versioning in subsequent experiments.

---

### 2.3 Feature-Level Fusion

After temporal aggregation, the summarized environmental features are **joined to the plant-level harvest dataset** using the following composite key:

* `experiment`
* `treatment`
* `replicate`

This results in a **feature-level fusion**, where:

* Each row in the final dataset represents **one plant**.
* Environmental features are **replicated across plants within the same replicate**, reflecting shared growth conditions.

This replication is expected and correct, as environmental sensors capture conditions at the replicate level rather than at the individual plant level.

---

### 2.4 Resulting Fused Dataset Structure

The fused dataset has the following properties:

* One row per plant
* Plant-level growth and yield attributes
* Aggregated environmental features representing early and mid-stage growth conditions
* No target leakage, as all environmental features precede the harvest measurements

---

### 2.5 Fusion Assumptions and Justifications

The fusion process is based on the following assumptions:

1. **Shared environmental exposure**
   All plants within the same experiment–treatment–replicate combination experience identical environmental conditions.

2. **Temporal representativeness**
   Aggregated sensor statistics over Day 7 and Day 14 sufficiently summarise early and mid-stage growth environments relevant to final yield.

3. **Analytical suitability**
   Feature-level fusion enables supervised learning models to associate environmental conditions with plant-level outcomes without violating temporal causality.
