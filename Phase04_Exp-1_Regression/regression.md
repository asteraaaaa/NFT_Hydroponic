# Synthesis and Discussion

## Overview

This study investigated the feasibility of predicting final hydroponic crop yield using early-stage environmental conditions and limited plant-level information. A sequence of controlled regression experiments (E1–E5) was designed to isolate the effects of **information timing**, **biomass context**, **environmental variability**, **data partitioning**, and **model optimisation** on predictive performance.

By structuring experiments around realistic decision-time snapshots rather than arbitrary feature combinations, the analysis provides insights not only into model accuracy, but also into **when and what information is most valuable** for yield prediction.

---

## Timing of Environmental Information (E1)

The first experiment evaluated whether extending environmental observation from Day 7 (V1) to Day 14 (V2) improves predictive performance.

Results indicate that **additional environmental exposure does not uniformly enhance prediction accuracy**. While distance-based models (e.g., k-NN) benefited from extended observation, tree-based ensemble models achieved strong performance using only Day-7 summaries, with minimal gains observed at Day 14.

This suggests that **early environmental conditions already encode much of the yield-relevant signal**, and that later environmental exposure provides diminishing marginal benefit for outcome prediction. From a practical standpoint, this implies that reliable yield estimates may be achievable earlier than expected, enabling more timely intervention decisions.

---

## Contribution of Early Biomass Information (E2)

The second experiment examined whether incorporating a single early biomass descriptor (V1+) improves prediction beyond environmental summaries alone.

The results demonstrate that **early biomass information captures individual plant variability not fully explained by shared environmental conditions**. Distance-based and neural models showed clear improvements when biomass was included, indicating that plant response heterogeneity plays a measurable role in determining final yield.

However, ensemble tree models exhibited limited or negative gains, suggesting that these models already infer much of the dominant structure from environmental features alone. This highlights an important trade-off: while biomass measurements can enhance prediction, their value is **model-dependent** and must be weighed against the cost and feasibility of collecting plant-level data in practice.

---

## Role of Environmental Variability (E3)

The third experiment assessed whether incorporating environmental variability metrics (standard deviation) improves yield prediction relative to mean conditions alone.

Contrary to expectations, variability features **did not improve predictive performance** for most models and often degraded accuracy. Even flexible non-linear models failed to consistently exploit variability information, indicating that **average environmental exposure dominates yield formation** under the studied conditions.

This finding suggests that short-term environmental fluctuations may be more relevant for stress detection or anomaly monitoring than for final yield regression. For outcome prediction, variability appears to provide secondary or redundant information rather than a primary explanatory signal.

---

## Robustness to Train–Test Split Ratio (E4)

To validate the stability of earlier conclusions, model performance was evaluated under both 70/30 and 80/20 train–test splits.

Performance metrics and model rankings remained identical across split ratios, demonstrating that the results are **not sensitive to moderate changes in training data availability**. This robustness indicates that the dataset size is sufficient for the evaluated regression task and that the observed trends are not artefacts of a particular data partitioning strategy.

---

## Impact of Hyperparameter Tuning (E5)

The final experiment compared baseline and tuned configurations for the top-performing models.

Selective hyperparameter tuning yielded **modest but consistent improvements** for the Random Forest model, while Gradient Boosting did not benefit from tuning and slightly degraded in performance. Importantly, tuning did not alter model rankings or invalidate conclusions drawn from baseline experiments.

These results confirm that baseline models were already strong and that tuning serves as a **refinement step rather than a fundamental performance driver**. This reinforces the validity of earlier comparisons and demonstrates appropriate restraint in model optimisation.

---

## Integrated Insights

Taken together, the experiments support several key conclusions:

1. **Early environmental conditions are highly informative**, with much of the predictive signal available by Day 7.
2. **Plant-level biomass information captures individual response variability**, but its utility depends on the model’s capacity to exploit non-linear and local relationships.
3. **Environmental variability contributes limited additional value** for final yield prediction compared to mean exposure.
4. **Model behaviour is stable across data splits**, supporting the reliability of the findings.
5. **Hyperparameter tuning refines but does not redefine outcomes**, validating the experimental design and baseline comparisons.

These findings suggest that early-stage, low-dimensional summaries can be sufficient for effective yield prediction, enabling practical and timely decision-making in hydroponic systems.

---

## Implications and Limitations

While the results are encouraging, several limitations should be noted. The analysis relies on aggregated environmental summaries rather than full time-series modelling, and conclusions may differ under conditions of extreme stress or higher environmental volatility. Additionally, biomass measurements were limited to a single descriptor, and richer phenotypic data may further enhance prediction.

Future work could explore time-series models, adaptive feature selection, or multi-target prediction to extend the current framework.

---

## Concluding Remarks

Overall, this study demonstrates a structured and interpretable approach to regression-based yield prediction that balances model performance, experimental rigor, and practical applicability. By aligning dataset design with decision-time constraints and validating findings through controlled experimentation, the analysis provides both predictive insight and methodological transparency.

