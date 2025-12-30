## 4. Dataset Version Preparation

### Goal

Construct multiple dataset versions that represent **different decision-time information scenarios** in the crop growth cycle, enabling controlled and interpretable comparison of predictive models.

All dataset versions are derived from the same post-fusion analytical base dataset to ensure fairness and reproducibility across experiments.

---

### 4.1 Design Rationale

In real hydroponic operations, predictive decisions may be required at different stages of cultivation. The amount and type of information available at these stages vary, and model performance should be evaluated under these realistic constraints.

Dataset versions are therefore designed to reflect **time-specific snapshots of available knowledge**, rather than arbitrary feature combinations. This allows the analysis to answer practical questions such as:

* How early can final yield be predicted?
* Does access to additional early-stage information materially improve predictions?
* How does predictive performance evolve as more environmental exposure is observed?

---

### 4.2 Dataset Version Structure

Three primary temporal perspectives are defined, corresponding to different points in the growth process.
For each temporal perspective, two complementary dataset variants are prepared:

* a baseline variant relying solely on environmental summaries up to that time point, and
* an extended variant that augments the same snapshot with a **single plant-level descriptor representing early biomass condition**.

To avoid introducing imputation bias, only rows with complete values for the required descriptor are retained in the extended variants.

---

### 4.3 Dataset Versions

#### V1 — Early Snapshot (Day 7)

**Interpretation**
Represents the earliest actionable decision point, suitable for rapid assessment and early intervention.

**Features**

* Aggregated environmental summaries from Day 1 to Day 7 (means)
* No information beyond Day 7
* Target variable: final harvest yield

This version evaluates how much early environmental conditions alone can explain eventual outcomes.

---

#### V1+ — Early Snapshot with Biomass Context

**Interpretation**
Represents early decision-making when environmental summaries are complemented by a single indicator of early plant biomass condition.

**Features**

* All features from V1
* One plant-level descriptor capturing early biomass state
* Only rows with complete biomass information are retained

This version evaluates whether early biomass condition improves prediction at the earliest stage.

---

#### V2 — Later Snapshot (Day 14)

**Interpretation**
Represents a later decision point where plants have experienced longer environmental exposure.

**Features**

* Aggregated environmental summaries from Day 1 to Day 14 (means)
* No separate Day 7 features retained
* Target variable: final harvest yield

This version assesses whether delaying decisions leads to improved predictive performance.

---

#### V2+ — Later Snapshot with Biomass Context

**Interpretation**
Represents a later decision point where environmental exposure and early biomass condition are both available.

**Features**

* All features from V2
* One plant-level descriptor capturing early biomass state
* Only rows with complete biomass information are retained

This version evaluates whether early biomass condition remains informative after extended environmental exposure.

---

#### V3 — Combined Temporal Snapshot

**Interpretation**
Represents a richer scenario that captures short-term environmental dynamics without explicitly modelling the full time series.

**Features**

* Day 7 and Day 14 environmental means
* Day 7 and Day 14 environmental variability measures (standard deviation)
* Target variable: final harvest yield

This version evaluates the contribution of environmental dynamics across multiple growth stages.

---

#### V3+ — Combined Temporal Snapshot with Biomass Context

**Interpretation**
Represents the most information-rich pre-harvest scenario considered in this study.

**Features**

* All features from V3
* One plant-level descriptor capturing early biomass state
* Only rows with complete biomass information are retained

This version evaluates the combined contribution of environmental dynamics and early biomass condition.

---

### 4.4 Summary of Dataset Versions

| Version | Temporal Information | Variability | Biomass Context |
| ------- | -------------------- | ----------- | --------------- |
| V1      | Day 7                | No          | No              |
| V1+     | Day 7                | No          | Yes             |
| V2      | Day 14               | No          | No              |
| V2+     | Day 14               | No          | Yes             |
| V3      | Day 7 + Day 14       | Yes         | No              |
| V3+     | Day 7 + Day 14       | Yes         | Yes             |

---

### 4.5 Methodological Notes

* All versions share the same target variable to ensure comparability.
* No scaling, discretisation, balancing, or feature selection is applied at this stage.
* Differences in model performance can therefore be attributed to **information availability and timing**, rather than preprocessing artefacts.
* Using a single biomass-related descriptor avoids redundancy while providing a clear control for early plant condition.

---

### 4.6 Output

The output of this step is a set of clearly defined dataset versions, each corresponding to a realistic decision scenario in hydroponic cultivation. These datasets form the basis for subsequent train–test splitting and experimental evaluation.
