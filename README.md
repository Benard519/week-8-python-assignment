# CORD-19 Data Analysis and Streamlit App

This project explores the **CORD-19 dataset** (COVID-19 research papers) using **Pandas, Matplotlib, and Streamlit**.
It is part of the Power Learn Project Africa assignment.

---

## Files

* `analysis.ipynb` → Jupyter Notebook with data cleaning, analysis, and visualizations.
* `analysis.py` → Python script version of the notebook.
* `app.py` → Streamlit app for interactive exploration.
* `metadata.csv` → Dataset (download separately).

---

## Setup Instructions

1. Clone the repo and install dependencies:

   ```bash
   pip install pandas matplotlib streamlit wordcloud jupyter
   ```

2. Download **metadata.csv** from the [CORD-19 Dataset](https://www.kaggle.com/datasets/allen-institute-for-ai/CORD-19-research-challenge) and place it in the project folder.

3. Run Jupyter Notebook:

   ```bash
   jupyter notebook analysis.ipynb
   ```

4. Run the Streamlit app:

   ```bash
   streamlit run app.py
   ```

---

## Expected Outputs

* Publications trend over years
* Top publishing journals
* Word frequency in paper titles
* Interactive Streamlit dashboard

---
