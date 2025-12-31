# China-Spain Trade Analysis Project

## 📊 Project Overview
A data analysis project exploring bilateral trade patterns between China and Spain from 2014 to 2024. This portfolio project demonstrates end-to-end data analysis skills, from data cleaning and transformation to statistical analysis.

**Why this analysis matters?** Understanding trade concentration and sectoral dependence is key for policymakers and firms exposed to China–Spain trade flows

**Author:** Eduard García Guillén
**Last updated:** December 2025

---

## 🎯 Project Objectives
- **Technical demonstration:** Python data analysis stack  
- **Economic analysis:** Understand China–Spain trade dynamics  
- **Methodology practice:** Complete data analysis pipeline

---

## 📁 Project Structure
```text
china-spain-trade-analysis/
│
├── data/
│   ├── processed/          # Cleaned and transformed data
│   └── raw/                # Original UN Comtrade data
│
├── notebooks/
│   ├── 01_exploratory_analysis.ipynb        # Data preparation pipeline
│   ├── 02_exploratory_analysis_14_24.ipynb  # 2014-2024 trend analysis
│   └── 03_exploratory_analysis_2024.ipynb   # Detailed 2024 product analysis
│
├── outputs/
│   ├── figures/        # Generated charts and graphs
│   └── tables/         # Intermediate and final data tables
│
├── src/
│   ├── _init__.py
│   ├── utils.py               # Helper functions (currency conversion, etc.)
│   └── kpis.py                # Key Performance Indicators calculations
│
│
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── .gitignore
```

---

## 🔧 Technical Stack
- **Language:** Python 3.8+
- **Data analysis:** pandas, numpy
- **Visualization:** matplotlib
- **Environment:** Jupyter Notebook
- **Version control:** Git

---

## 📈 Analyses Performed

### 1. Data Cleaning & Preparation
- Raw data validation and quality assessment
- Currency standardization (USD → EUR)
- Handling missing values and outliers
- Data type optimization and standardization

### 2. Time-Series Analysis (2014–2024)
- Annual trade volume evolution
- Trade balance and coverage ratio
- Herfindahl–Hirschman Index (HHI)
- Year-over-year comparative analysis

### 3. Product-Level Analysis (2024)
- Top 5 imported and exported products
- Historical evolution of key product categories
- Compound Annual Growth Rate (CAGR) calculations
- Lorenz curves and Gini index for concentration analysis

---
## 📊 Key Findings

### Trade Patterns
- Trade Volume Patterns:
- Peak trade activity observed in 2017
- Post-2020 recovery and stabilization

### Product Structure
- Top China exports to Spain: Electrical machinery, vehicles, apparel
- Top China imports from Spain: Ores, pharmaceuticals, machinery
- High-growth sectors: Vehicle exports (24% CAGR), meat imports (15% CAGR)

### Market Concentration
- High Gini indices (~80%) indicating concentrated trade
- Similar concentration levels for both imports and exports

---

## 🚀 Running the Analysis
Install the requirements.txt and Execute notebooks in order:
1. `exploratory_analysis.ipynb`     
2. `exploratory_analysis_14_24.ipynb` 
3. `exploratory_analysis_2024.ipynb` 

---

## 📝 Data Sources
- **Primary Source:** UN Comtrade Database
- **Period:** 2014-2024
- **Coverage:** Bilateral trade between China and Spain
- **Product Classification:** HS 2-digit codes

Note: Data used for demonstration and portfolio purposes

---

## 🔍 Future Enhancements
- Incorporate more recent data
- Add additional trade partners for comparison
- Include macroeconomic indicators
- Interactive dashboards 
- Geographic visualizations 
- Automated reporting system

---

## 🤝 Contributing
This is a portfolio project, but feedback and suggestions are welcome.

---

## 🙏 Acknowledgments
UN Comtrade for providing trade data

---

## 📧 Contact
**Eduard García Guillén**  
📩 egarciaguillen@hotmail.com  
🔗 LinkedIn: https://www.linkedin.com/in/eduardgargui