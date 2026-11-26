# NFT Hydroponic Yield Prediction — Data Mining Project

Can we predict how much lettuce an NFT (Nutrient Film Technique) hydroponic system will produce, using only what the sensors see in the first one or two weeks?

This repository holds the full data mining pipeline: multi-source data fusion, EDA, and **regression, classification and clustering** experiments on real hydroponic experiment data, plus two Streamlit apps.

**Course:** Data Mining (CSC4600-1), Universiti Putra Malaysia
**Theme:** Using Multi-Source Data Fusion & Data Mining to Address Global Challenges
**Lecturer:** Prof. Ts. Dr. Nurfadhlina Mohd Sharef
**Group:** NyoNyo

| | |
| --- | --- |
| 📄 Full report (77 pages) | [`docs/CSC4600 Report.pdf`](docs/CSC4600%20Report.pdf) |
| 🌐 Project website (Canva) | https://avantive.my.canva.site/nyonyo |
| 🔗 Follow-up project | [**hydro-yield**](https://github.com/asteraaaaa/hydro-yield): the models from this pipeline served by a FastAPI + React decision-support system (CSC4704) |

![EDA dashboard: final yield distribution and yield by treatment](docs/images/eda-dashboard.jpg)

---

## 📊 Dataset

[**HydroGrowNet**](https://data.mendeley.com/datasets/g6cm3v3wdp/5) (Mendeley Data, version 5): three controlled NFT lettuce experiments, each with two treatments and three replicates. We merged four sources into `dataset.xlsx`:

* **Environmental** sensors: air temperature, relative humidity, light (lux)
* **Water quality**: pH, EC, TDS, water temperature
* **Seedling / biomass** measurements
* **Harvest yield**: final total weight per plant (the prediction target)

After fusion there is **one row per plant (216 plants)**. Sensor time series are aggregated into early-growth features (mean, variability, extremes) so no harvest information leaks into the inputs.

| Dataset version | Features from | Used for |
| --- | --- | --- |
| V1 | Day 7 | earliest possible prediction |
| V2 | Day 14 | more growth history |
| V3 | Day 7 + Day 14 | environmental variability |
| V1+, V2+, V3+ (`*p`) | as above + seedling biomass | effect of biomass features |

Each version is split four ways (**group-based** vs **random**, **70/30** vs **80/20**). Group splits keep all plants from one experimental unit on the same side to prevent leakage.

---

## 🔬 Results

| Task | Selected model | Result (from the report) |
| --- | --- | --- |
| **Regression**: final yield (g) | Random Forest (V2) | MAE **22.16 g**, RMSE **28.84 g**, R² **0.93** |
| **Classification**: Low / Medium / High yield | SVM (RBF kernel) | mean accuracy **0.916**, macro F1 **0.913** across all versions and splits |
| **Clustering**: growth patterns | K-Means (k = 3) | silhouette **0.735**, covers every plant |

Key findings:

* **Day 7 is already enough.** Moving from Day 7 to Day 14 features barely changes accuracy, so useful predictions can be made in the first week, while there is still time to intervene.
* **The result is robust.** Changing the split from 70/30 to 80/20 gives identical errors, and tuning or adding biomass/variability features brings little gain for Random Forest.
* **The manual pipeline is near-optimal.** FLAML AutoML reaches MAE 21.68 g and R² 0.928, comparable to the hand-built Random Forest.
* **Explainability.** Feature importance, permutation importance and SHAP show that light, air temperature and pH dominate yield predictions.
* DBSCAN scored a silhouette of 1.0, but only after labelling many plants as noise, so K-Means was preferred for profiling the whole dataset.

---

## 🖥️ Apps

### HydroYield (Phase05)

Enter early-stage conditions and get an estimated yield, a yield category and a growth-pattern cluster, with a feature-importance chart.

![HydroYield app: estimated final yield, yield category, cluster and key factors](docs/images/hydroyield-app.jpg)

The app uses lightweight deployment models retrained in `Phase05_Model_Building` on **seven Day-7 sensor means** (pH, EC, TDS, water temperature, light, humidity, air temperature):

* a Random Forest regressor and a Random Forest classifier
* yield classes split at **101.4 g** and **280 g**
* K-Means with **4** clusters

These simplify the report's experimental models above, so their numbers differ slightly. The same five `.pkl` files power the [hydro-yield](https://github.com/asteraaaaa/hydro-yield) system.

### EDA dashboard (Phase03)

Explore yield and environmental conditions by dataset version, treatment, replicate and Day 7 / Day 14 window.

---

## 🚀 Run It

```bash
conda create -n NFT_Hydroponic python=3.13
conda activate NFT_Hydroponic
pip install -r requirements.txt

streamlit run Phase05_Model_Building/streamlit_app.py        # HydroYield app
streamlit run Phase03_Exploratory_Data_Analysis/eda_dashboard.py   # EDA dashboard
jupyter notebook                                            # open the notebooks
```

Run each notebook from its own folder; paths are relative to it.

---

## 📂 Project Structure

```text
.
├── Phase01_Data_Inspection/          # Data quality checks on dataset.xlsx
├── Phase02_Data_Preprocessing/       # Cleaning → fusion → post-fusion cleaning → dataset versions → splits
│   ├── dataset_version_preparation/  #   V1, V2, V3 and the + (biomass) variants
│   └── train_test_splits/            #   shared by every modelling notebook
├── Phase03_Exploratory_Data_Analysis/# EDA notebooks + Streamlit EDA dashboard
├── Phase04_Exp-1_Regression/         # Yield regression, AutoML (FLAML), SHAP
├── Phase04_Exp-2_Classification/     # Low / Medium / High yield classification
├── Phase04_Exp-3_Clustering/         # K-Means, DBSCAN, GMM growth-pattern clustering
├── Phase05_Model_Building/           # Final deployment models (.pkl) + HydroYield Streamlit app
├── archive/                          # Early exploration: raw experiment files, first cleaning notebooks
├── docs/                             # Report and README images
├── dataset.xlsx                      # Merged HydroGrowNet data (input to Phase01/02)
└── requirements.txt
```

---

## 👥 Team (Group NyoNyo)

* Adibah Nawal Binti Muhammad Lukman
* Filzah Irdina Binti Ramdan
* Nurul Izzah Mardhiyyah Binti Mahmud

## 📜 Licence and Data

Code: [MIT](LICENSE). The HydroGrowNet data belongs to its authors; see the [dataset page](https://data.mendeley.com/datasets/g6cm3v3wdp/5) for its licence and citation.
