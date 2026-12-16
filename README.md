<<<<<<< HEAD
# Retail Customer Segmentation

**An unsupervised machine learning and interactive Streamlit web application for segmenting retail customers by demographic and spending behavior.**

[![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.56.0-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.8.0-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![Plotly](https://img.shields.io/badge/Plotly-6.7.0-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/)
[![GitHub Repo](https://img.shields.io/badge/GitHub-Retail--Customer--Segmentation-181717?logo=github)](https://github.com/girubakharanv/Retail-Customer-Segmentation)

A machine learning application that groups retail customers into meaningful segments based on their demographic characteristics and spending behaviour. Users can enter customer details through a multi-page Streamlit interface to predict a customer's segment using a trained K-Means clustering model, and explore all 1,000 customer clusters—alongside their own predicted position—in an interactive 3D visualization.

---

## Project Overview

Customer segmentation is the practice of dividing a customer base into distinct groups whose members share similar attributes or purchasing behaviors. Rather than treating every shopper identically, retailers use segmentation to understand differences in age, income capacity, and spending tendencies across their audience.

Retail businesses often collect demographic and behavioral records without predefined category labels. Because manual rule-based grouping becomes brittle as customer attributes interact across multiple dimensions, unsupervised machine learning provides a systematic way to uncover natural groupings directly from data.

This project addresses that need by applying distance-based clustering (`KMeans`) to retail customer records and serving the resulting model inside a clean, four-page Streamlit application for real-time segment prediction and interactive 3D cluster exploration.

---

## Project Objectives

- **Identify customer groups** directly from unlabeled retail demographic and spending data using unsupervised clustering.
- **Understand spending behaviour** across age brackets, income levels, and gender distributions.
- **Analyze customer characteristics** for each discovered cluster using dataset summary statistics.
- **Predict the segment of new customers** from user-entered attributes via the exact training preprocessing pipeline.
- **Visualize customer clusters interactively** in 3D space (`Age`, `Annual Income (k$)`, and `Spending Score (1-100)`), including highlighting the user's latest predicted point.

---

## Dataset Information

- **Dataset Filename:** `store_customers.csv`
- **Number of Records:** `1,000` customer rows (`CustomerID` range `1000`–`1999`, `0` duplicate rows)
- **Number of Columns:** `5` total (`1` identifier column + `4` modeling features)

| Column Name | Data Type | Non-Null Count | Range / Categories | Feature Description |
| :--- | :--- | :--- | :--- | :--- |
| `CustomerID` | `int64` | `1,000` | `1000` – `1999` | Unique customer identifier (dropped before clustering) |
| `Gender` | `object` (`str`) | `997` (`3` missing) | `F` (`522`), `M` (`475`) | Customer gender used as a categorical feature |
| `Age` | `float64` | `994` (`6` missing) | `18.0` – `80.0` (mean `38.94`) | Customer age in years |
| `Annual Income (k$)` | `float64` | `996` (`4` missing) | `15.0` – `144.1` (mean `57.15`) | Estimated annual income in thousands of dollars |
| `Spending Score (1-100)` | `float64` | `994` (`6` missing) | `1.0` – `92.0` (mean `42.65`) | Assigned spending score reflecting purchasing activity |

---

## Machine Learning Methodology

The end-to-end unsupervised clustering workflow implemented in `unsupervised.ipynb` and reused at inference time in `services/segmentation.py` follows these stages:

1. **Data Loading:** Load the 1,000-record dataset from `store_customers.csv` using `pandas.read_csv()`.
2. **Exploratory Data Analysis:** Check dataset shape, data types, missing values (`19` total missing entries across `4` feature columns), duplicate rows (`0`), negative numeric values (`0`), and IQR outliers (`72` flagged in `Age`, retained for modeling), alongside univariate and bivariate visualizations.
3. **Data Preprocessing:**
   - Drop the identifier column `CustomerID`.
   - Impute missing numeric values (`Age`, `Annual Income (k$)`, `Spending Score (1-100)`) with `SimpleImputer(strategy="median")`.
   - Impute missing `Gender` entries with `SimpleImputer(strategy="most_frequent")`.
   - Encode `Gender` (`F` -> `0`, `M` -> `1`) using `LabelEncoder()`.
4. **Feature Selection:** Retain the exact 4-feature order `["Gender", "Age", "Annual Income (k$)", "Spending Score (1-100)"]`.
5. **Feature Scaling:** Standardize all 4 features to zero mean and unit variance using `StandardScaler()` so distance calculations are not dominated by income or age scale.
6. **Clustering Algorithm Comparison & Model Training:**
   - **K-Means Clustering (`KMeans`):** Trained with `n_clusters=5`, `init="k-means++"`, `n_init=10`, and `random_state=42`. K-Means partitions records by minimizing within-cluster sum of squared Euclidean distances to **5 centroids** (`K = 5`), iteratively assigning each scaled customer vector to its nearest centroid and updating centroid positions until convergence.
   - Evaluated alongside `AgglomerativeClustering(n_clusters=5)` and `DBSCAN(eps=1.0, min_samples=5)` using Silhouette Score, where K-Means achieved the highest score (`0.4533`).
7. **Cluster Assignment:** Assign each customer in `store_customers.csv` to one of the 5 clusters (`0` through `4`) via `kmeans.predict(scaled_features)`.
8. **Model Saving:** Persist the trained K-Means estimator to `kmeans_model.pkl` using `joblib.dump`.
9. **Prediction Pipeline:** At inference time, `services/segmentation.py` loads `kmeans_model.pkl`, reproduces the exact imputer, `LabelEncoder`, column ordering, and `StandardScaler` transformations, validates user inputs (`Male`/`Female` mapped to `M`/`F`, `Age` 18–100, `Annual Income` 1–500 k$, `Spending Score` 1–100), and returns the predicted cluster index.

---

## Exploratory Data Analysis

The exploration notebook (`unsupervised.ipynb`) implements the following visual analyses prior to modeling:

- **Annual Income Distribution (`seaborn.histplot`):** Histogram with kernel density estimate (`kde=True`) examining the spread of `Annual Income (k$)`.
- **Age vs. Annual Income by Gender (`seaborn.scatterplot`):** Bivariate scatter plot comparing `Age` against `Annual Income (k$)` colored by `Gender`.
- **Gender Breakdown with Average Metrics (`matplotlib.pyplot.pie`):** Pie chart showing the proportion of `F` and `M` customers annotated with each group's average income and average spending score.
- **2D K-Means Cluster Plot (`seaborn.scatterplot`):** Post-clustering scatter plot of `Annual Income (k$)` vs. `Spending Score (1-100)` colored and styled by assigned K-Means `Cluster`.

---

## Customer Segmentation

Passing the preprocessed 1,000 records from `store_customers.csv` through `kmeans_model.pkl` produces 5 distinct clusters (`Segment 0` through `Segment 4`). The table below summarizes the observed characteristics computed directly from the clustered dataset:

| Segment | Customer Count | Share (%) | Gender Composition | Mean Age (Range) | Mean Annual Income (Range) | Mean Spending Score (Range) | Observed Profile Summary |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Segment 0** | `159` | `15.9%` | `159` Female (`F`) | `43.7` (`34`–`62`) | `$75.6k` (`46.1`–`104.9`) | `33.1` (`3`–`57`) | Mid-to-mature female customers with upper-mid income and moderate-to-low spending scores |
| **Segment 1** | `135` | `13.5%` | `135` Male (`M`) | `43.1` (`32`–`61`) | `$75.7k` (`44.1`–`109.2`) | `34.0` (`1`–`62`) | Mid-to-mature male customers with upper-mid income and moderate-to-low spending scores |
| **Segment 2** | `126` | `12.6%` | `67` Female, `59` Male | `66.8` (`50`–`80`) | `$108.0k` (`77.1`–`144.1`) | `4.9` (`1`–`22`) | Older, highest-income cohort across both genders with very low spending scores |
| **Segment 3** | `299` | `29.9%` | `299` Female (`F`) | `30.3` (`18`–`43`) | `$36.8k` (`15.0`–`62.8`) | `55.6` (`26`–`83`) | Younger female customers with lower-to-mid income and higher spending scores |
| **Segment 4** | `281` | `28.1%` | `281` Male (`M`) | `30.8` (`18`–`39`) | `$36.6k` (`15.0`–`59.9`) | `55.5` (`25`–`92`) | Younger male customers with lower-to-mid income and higher spending scores |

---

## Interactive Streamlit Web Application

The application is built with Streamlit (`st.navigation` and `st.Page`) using a collapsible Deep Forest Green sidebar (with a circular double-chevron toggle button that switches between expanded icon+label view and collapsed icon-only view), a slim top header, and a Warm Ivory (`#FAF7F0`) and Soft Cream (`#FFFDF8`) UI theme.

1. **Home (`views/home.py`)**
   - Introduces the **Retail Customer Segmentation** project with a hero banner, a **Get Started** call-to-action button (which navigates directly to `Predict Segment`), and three summary cards covering Customer Segmentation, ML Prediction, and Interactive Visualization.
2. **Predict Segment (`views/predict.py`)**
   - Two-column interface where users enter **Gender** (`Male` / `Female`), **Age**, **Annual Income (in k$)**, and **Spending Score (1–100)**.
   - Validates inputs, runs the exact preprocessing and `kmeans_model.pkl` inference pipeline, and displays the predicted segment (`Segment 0`–`Segment 4`) alongside the submitted profile and factual cluster statistics.
3. **Visualization (`views/visualization.py`)**
   - Renders an interactive Plotly 3D scatter plot of all 1,000 customer records colored by their K-Means cluster.
   - When a prediction has been made in the current session, overlays a highlighted **`You`** diamond marker and legend entry at the user's exact coordinates.
4. **Contact & Credits (`views/contact.py`)**
   - Displays the project overview, verified technology stack badges, developer details, and clickable GitHub, LinkedIn, and email links.

> **Application Screenshots:** No static `.png`/`.jpg` screenshot files are currently stored in the repository (SVG UI assets live in `assets/`). Run the application locally with `python -m streamlit run app.py` to view the **Home**, **Predict Segment**, **Visualization**, and **Contact & Credits** screens live.

---

## 3D Customer Cluster Visualization

The **Visualization** page uses `plotly.graph_objects.Scatter3d` rendered via `st.plotly_chart(..., theme=None)` on a dark navy/charcoal canvas (`#0E1722`) to provide clear contrast across all five segments:

- **X-axis:** `Age`
- **Y-axis:** `Annual Income (k$)`
- **Z-axis:** `Spending Score (1–100)`
- **Cluster-Based Colour Coding:** Distinct colors mapped to `Segment 0` (`#10B981`), `Segment 1` (`#38BDF8`), `Segment 2` (`#FACC15`), `Segment 3` (`#A855F7`), and `Segment 4` (`#F472B6`), with record counts in the legend.
- **Interactive Controls:** Supports 3D orbit rotation, scroll zooming, panning, legend toggling, and hover tooltips showing `Segment`, `Customer ID`, `Gender`, `Age`, `Annual Income`, and `Spending Score`.
- **Predicted `"You"` Highlight:** After predicting a customer on **Predict Segment**, the 3D view renders a labeled **`You`** diamond marker (`#FF4D4F` with white outline and subtle halo) so the user can visually inspect where their input falls relative to existing clusters.

---

## Technology Stack

- **Programming:** Python (`3.14.2` verified)
- **Machine Learning:** Scikit-learn (`1.8.0`), NumPy (`2.4.2`), Pandas (`3.0.2`)
- **Visualization:** Plotly (`6.7.0` in Streamlit app), Matplotlib & Seaborn (in `unsupervised.ipynb`)
- **Web Application:** Streamlit (`1.56.0`)
- **Model Persistence:** Joblib (`1.5.3`)

---

## Project Architecture

```mermaid
flowchart LR
    A["store_customers.csv (1,000 Records)"] --> B["Data Preprocessing\n(Drop CustomerID, Median/Mode Imputation, LabelEncoder)"]
    B --> C["Feature Scaling\n(StandardScaler on 4 Features)"]
    C --> D["K-Means Clustering\n(n_clusters=5, random_state=42)"]
    D --> E["Model Persistence\n(kmeans_model.pkl via Joblib)"]
    E --> F["Streamlit Application\n(app.py + services/segmentation.py)"]
    F --> G["Predict Segment\n(Validation, Inference & 'You' State)"]
    F --> H["3D Visualization\n(Plotly Scatter3d + 'You' Marker)"]
```

---

## Project Folder Structure

```text
unsupervised/
├── .streamlit/
│   └── config.toml                # Streamlit light theme (Warm Ivory & Deep Forest Green)
├── assets/
│   ├── hero_bags.svg              # Home page shopping bag & botanical SVG illustration
│   ├── hero_wave.svg              # Soft green wave accent SVG
│   ├── logo_full.svg              # Expanded sidebar logo (cart icon + Retail Analytics)
│   └── logo_icon.svg              # Collapsed sidebar cart icon
├── components/
│   ├── __init__.py
│   ├── layout.py                  # Shared slim top header and reusable card helpers
│   └── styles.py                  # Custom CSS for sidebar, collapse toggle, cards, and typography
├── services/
│   ├── __init__.py
│   └── segmentation.py            # Cached data/model loader, input validation, and prediction
├── views/
│   ├── home.py                    # Home landing page
│   ├── predict.py                 # Predict Segment page
│   ├── visualization.py           # Customer Segmentation – 3D View page
│   └── contact.py                 # Project Contact & Credits page
├── app.py                         # Streamlit entrypoint (st.logo & st.navigation)
├── kmeans_model.pkl               # Saved trained KMeans(n_clusters=5) model
├── requirements.txt               # Python package dependencies
├── store_customers.csv            # Retail customer dataset (1,000 rows, 5 columns)
└── unsupervised.ipynb             # EDA, preprocessing, model comparison, and model export notebook
```

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/girubakharanv/Retail-Customer-Segmentation.git
   cd Retail-Customer-Segmentation
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv .venv
   ```

3. **Activate the environment:**
   - **Windows (PowerShell):**
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```

---

## How to Use the Application

1. Launch the app (`streamlit run app.py`) to open the **Home** page.
2. Click **Get Started** or select **Predict Segment** from the left sidebar.
3. Fill in the customer attributes in the **Enter Customer Details** card:
   - **Gender:** `Male` or `Female`
   - **Age:** Integer between `18` and `100`
   - **Annual Income (in k$):** Value between `1` and `500`
   - **Spending Score (1–100):** Integer between `1` and `100`
4. Click **Predict Segment**. The right-hand **Prediction Result** panel will display the assigned segment (`Segment 0`–`Segment 4`) along with the submitted profile and dataset cluster statistics.
5. Open **Visualization** in the sidebar to explore all 1,000 customers in the 3D scatter plot and inspect your **`You`** diamond marker positioned within the cluster space.
6. Open **Contact & Credits** for project summary details, verified technologies, and developer links.

---

## Model Information

- **Algorithm:** `KMeans` (`sklearn.cluster.KMeans`, `init="k-means++"`, `n_init=10`, `max_iter=300`, `random_state=42`)
- **Cluster Count:** `5` (`Segment 0` to `Segment 4`)
- **Input Features (in exact order):** `["Gender", "Age", "Annual Income (k$)", "Spending Score (1-100)"]`
- **Preprocessing:**
  - `SimpleImputer(strategy="median")` for `Age`, `Annual Income (k$)`, and `Spending Score (1-100)`
  - `SimpleImputer(strategy="most_frequent")` and `LabelEncoder` (`F` -> `0`, `M` -> `1`) for `Gender`
  - `StandardScaler` applied across all 4 encoded features
- **Evaluation Metric (from `unsupervised.ipynb`):**
  - `KMeans (n_clusters=5)` Silhouette Score: **`0.4533`**
  - Compared against `AgglomerativeClustering (n_clusters=5)`: `0.4188` and `DBSCAN (eps=1.0, min_samples=5)`: `0.3365`

> *Note: `kmeans_model.pkl` was serialized under `scikit-learn 1.6.1` and loads in `scikit-learn 1.8.0` with a version mismatch warning suppressed in `services/segmentation.py`.*

---

## Future Enhancements

The following extensions are **potential future improvements** and are not currently implemented:

- **Additional Customer Behaviour Features:** Incorporate purchase frequency, recency, product category preferences, or basket size for richer multi-dimensional segmentation.
- **Improved Cluster Interpretation:** Add automated centroid radar/bar comparisons and dynamic segment summaries directly inside the Visualization page.
- **Customer Segment Recommendations:** Provide data-driven retention and engagement suggestions tailored to each predicted cluster's spending profile.
- **More Interactive Analytics:** Support CSV batch upload for multi-customer segment prediction and downloadable segmented reports.

---

## Developer Information

- **Name:** Girubakharan V
- **Education:** B.Tech – Artificial Intelligence and Data Science (3rd Year), Saranathan College of Engineering, Trichy, Tamil Nadu
- **Role:** Aspiring Machine Learning Engineer | AI & Data Science Student
- **GitHub:** [github.com/girubakharanv](https://github.com/girubakharanv)
- **Repository:** [github.com/girubakharanv/Retail-Customer-Segmentation](https://github.com/girubakharanv/Retail-Customer-Segmentation)
- **LinkedIn:** [linkedin.com/in/girubakharan-v/](https://www.linkedin.com/in/girubakharan-v/)
- **Email:** [girubakharanv@gmail.com](mailto:girubakharanv@gmail.com)

---

## License

No `LICENSE` file is currently specified in this repository. All project rights remain with the repository owner until an explicit open-source license is added.
=======
# Retail-Customer-Segmentation
ML-Based Retail Customer Segmentation
>>>>>>> 467418d7e2dd0b7c9bba2223860d800f82548210
