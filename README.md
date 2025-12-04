# Weather Data Visualizer – Adarsh

This project analyzes real-world weather data using Python.  
It includes data cleaning, statistical analysis, grouping, and visualization using Pandas, NumPy, and Matplotlib.

This project is created as a part of the **Programming for Problem Solving using Python** course assignment.

---

## 📂 Project Structure

```
weather-data-visualizer-adarsh
│
├── data/
│ ├── raw_weather.csv
│ └── cleaned_weather.csv
│
├── scripts/
│ └── weather_analysis.py
│
├── plots/
│ ├── daily_temperature.png
│ ├── monthly_rainfall.png
│ ├── humidity_vs_temperature.png
│ └── combined_plots.png
│
├── report/
│ └── REPORT.md
│
└── README.md
```


---

## 📘 Dataset Description

The dataset contains daily weather records including:

- `date` — Date of observation  
- `meantemp` → cleaned & renamed to `temperature`  
- `humidity`  
- `wind_speed`  
- `meanpressure` → cleaned & renamed to `pressure`  
- `rainfall` — added during cleaning (dataset did not contain rainfall info)  

The dataset has **1462 rows** of real weather data.

---

## 🚀 Features Implemented (as per assignment)

### ✔ 1. Data Loading & Inspection
- Loaded using Pandas
- Displayed `head()`, column names, and data info

### ✔ 2. Data Cleaning
- Converted `date` to `datetime`
- Renamed columns to standard names
- Added missing rainfall column
- Handled missing data safely
- Added `month` and `year` columns
- Exported cleaned data to `cleaned_weather.csv`

### ✔ 3. Statistical Analysis (NumPy + Pandas)
- Daily mean, min, max, std deviation
- Monthly aggregated statistics
- Yearly aggregated statistics

### ✔ 4. Visualizations (Matplotlib)
- Line chart — Daily Temperature Trend  
- Bar chart — Monthly Rainfall Totals  
- Scatter plot — Humidity vs Temperature  
- Combined figure — Temperature & Rainfall  

All images saved inside `plots/`.

### ✔ 5. Grouping & Aggregation
- Grouped data by month  
- Grouped data by season (Winter, Summer, Monsoon, Autumn)  
- Calculated average values of temperature, humidity, and rainfall

---

## 🛠️ Tools & Libraries Used

- Python 3  
- Pandas  
- NumPy  
- Matplotlib  
- VS Code  

---

## 📄 Assignment Outcomes / Insights

- Temperature varies seasonally with observable winter lows and summer highs  
- Humidity increases during monsoon months  
- Pressure remains highest in winter  
- Rainfall (set to 0 in dataset) does not influence temperature trends here  
- Seasonal grouping shows clear climate behavior patterns  

These insights can support climate awareness and academic analysis.

---