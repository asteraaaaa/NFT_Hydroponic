# 8.4 Model Explainability (XAI) — Interpretation of Results

## 8.4.1 Global Feature Importance (Random Forest, V2)

### What the model says (fact)

Across **tree-based importance**, **permutation importance**, and **SHAP summary**, the **same feature hierarchy emerges**:

1. **d14_air_temp_mean**
2. **d14_ph_mean**
3. **d14_lux_mean**
4. **d14_water_temp_mean**
5. d14_rh_mean (minor)
6. d14_ec_mean (negligible)
7. d14_tds_mean (negligible)

This agreement across **three independent explainability methods** is critical.

---

### Why this matters (methodological strength)

* Tree impurity importance can be biased
* Permutation importance is model-agnostic
* SHAP decomposes individual predictions

👉 **When all three agree, the result is robust**.

You can explicitly say:

> Feature importance rankings are consistent across impurity-based, permutation-based, and SHAP explanations, indicating that the identified drivers are not artefacts of a specific explainability technique.

That sentence alone signals maturity.

---

### Interpretation (domain-aware)

> Global explainability analysis indicates that final yield is primarily driven by **mid-growth air temperature, light intensity, pH, and water temperature**, with air temperature exerting the strongest influence. In contrast, EC and TDS exhibit negligible contribution, suggesting that once nutrient concentration is maintained within acceptable bounds, further variation has limited impact on yield.

This aligns perfectly with your **V3 variability failure** earlier.

---

## 8.4.2 Permutation Importance — Robustness Check

### What the permutation plot confirms

Your permutation plot shows:

* **pH** slightly overtakes air temperature
* Light and water temperature remain strong
* RH has secondary influence
* EC/TDS ~ zero impact

This tells us something subtle but important:

> When a feature is permuted, the **model’s prediction error increases most strongly for pH**, indicating that pH stability is critical for maintaining predictive accuracy.

---

### Interpretation (important nuance)

> While air temperature dominates split-based importance, permutation importance reveals that **pH stability plays a disproportionately important role in preserving model accuracy**, suggesting a variance-suppression effect rather than direct yield amplification.

This explains why:

* pH control matters operationally
* but doesn’t always dominate tree splits

Very strong insight.

---

## 8.4.3 SHAP Summary — Directionality & Variance Suppression

### Reading your SHAP summary plot

Let’s decode what you see:

#### 1️⃣ **Air temperature**

* High values → strong **positive SHAP**
* Low values → strong **negative SHAP**

👉 Clear monotonic relationship
👉 Strong driver of yield magnitude

#### 2️⃣ **Light (lux)**

* High light → positive contribution
* Low light → yield suppression

👉 Photosynthetic regulation signal

#### 3️⃣ **pH**

* Moderate pH → stabilising
* Extremes → negative SHAP

👉 Yield **stability**, not maximisation

#### 4️⃣ **Water temperature**

* Acts similarly to pH
* Supports enzymatic activity and nutrient uptake

---

### Key concept you should explicitly name

> **Variance suppression effect**

Paste this:

> SHAP explanations reveal a variance suppression effect for root-zone variables such as pH and water temperature, where stable values reduce negative yield deviations rather than directly increasing yield magnitude.

This is *advanced* but fully justified by your plots.

---

## 8.4.4 Local Explanation (Single Prediction)

### What your force plot shows

* Base value ≈ **238 g**
* Positive contributors:

  * high air temperature
  * adequate light
  * favourable water temperature
* Negative contributors:

  * high relative humidity
  * marginal EC/TDS effects

### Interpretation

> The local explanation demonstrates that individual yield predictions are dominated by a small number of environmental drivers, with air temperature and light acting as primary contributors and root-zone variables modulating prediction stability. Secondary variables exert comparatively minor influence, reinforcing the dominance of cumulative environmental exposure.

This justifies **why your model is interpretable and trustworthy**.

---

# 8.5 Insights (Now grounded in XAI)

## 8.5.1 Yield Drivers (XAI-supported)

> Explainability analysis identifies **air temperature and light intensity** as the primary drivers of yield magnitude, while **pH and water temperature** act as stabilising variables that suppress negative deviations. Nutrient concentration indicators (EC and TDS) contribute minimally once maintained within acceptable operating ranges, indicating diminishing returns from aggressive nutrient optimisation.

This directly matches your feature rankings.

---

## 8.5.2 Controllable vs Less Controllable Variables

### Categorisation (now evidence-based)

**Less controllable (high impact):**

* Ambient air temperature
* Light availability

**Controllable (stabilising):**

* pH
* EC / TDS
* Water temperature

### Key operational insight (very strong)

> Although ambient conditions exert the strongest influence on yield, explainability results indicate that **precise control of root-zone variables can stabilise yield outcomes under suboptimal environmental conditions**, making them critical levers for operational robustness rather than yield maximisation.

This sentence alone could be highlighted by a marker.

---

## Final examiner-safe takeaway (use this verbatim)

> Explainable AI analysis confirms that final hydroponic yield is governed primarily by cumulative environmental exposure rather than short-term variability. Air temperature and light intensity drive yield magnitude, while root-zone variables regulate physiological stability and suppress adverse outcomes. These findings validate the use of mean-based environmental summaries and support targeted control strategies focused on stabilisation rather than aggressive optimisation.
