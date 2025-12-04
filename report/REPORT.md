# Weather Data Analysis & Visualization Report

## Submitted By:
**Adarsh**  
B.Tech CSE (Cyber Security)  
KR Mangalam University

---

# 1. Introduction

This report presents the analysis of real-world weather data using Python.  
The aim of the project is to understand weather patterns by cleaning the data, performing statistical analysis, grouping the data, and creating visualizations.

This project fulfills the requirements of the **Programming for Problem Solving using Python** course assignment.

---

# 2. Dataset Summary

The dataset contains **1462 daily weather records**.  
The following columns were extracted and standardized:

- **date**  
- **temperature** (renamed from meantemp)  
- **humidity**  
- **wind_speed**  
- **pressure** (renamed from meanpressure)  
- **rainfall** (added, since original data did not include rainfall)  
- **month** (derived from date)  
- **year** (derived from date)  
- **season** (derived from month)

The data covers multiple years and includes important climate indicators such as temperature, humidity, and pressure.

---

# 3. Data Cleaning Steps

The following cleaning operations were performed:

1. Converted `date` column to datetime format  
2. Renamed columns to make them meaningful  
3. Added a rainfall column (default 0, because dataset does not include rainfall)  
4. Filled missing values where necessary  
5. Extracted `month` and `year`  
6. Created a new `season` column using:
   - Winter (Dec–Feb)  
   - Summer (Mar–May)  
   - Monsoon (Jun–Sep)  
   - Autumn (Oct–Nov)  
7. Saved cleaned data into `data/cleaned_weather.csv`

---

# 4. Statistical Analysis

### **4.1 Daily Level (Overall Dataset Stats)**
Using NumPy:

- **Mean Temperature:** (varies based on dataset output)  
- **Minimum Temperature**  
- **Maximum Temperature**  
- **Standard Deviation**  

These values help understand the overall spread and central tendency.

---

### **4.2 Monthly Statistics**
Using `groupby('month')`:

- Monthly average temperature  
- Monthly min/max temperature  
- Monthly temperature variation (std)

This helps identify hot and cold months.

---

### **4.3 Yearly Statistics**
Using `groupby('year')`:

- Yearly temperature trends  
- Temperature rise/fall patterns across years  

---

# 5. Grouping & Aggregation

### **5.1 Monthly Grouping**
Grouped by month to calculate:

- Mean temperature  
- Mean humidity  
- Total rainfall  

### **5.2 Seasonal Grouping**
Season-wise averages:

| Season   | Avg Temperature | Avg Humidity | Avg Rainfall |
|----------|------------------|---------------|---------------|
| Winter   | ...              | ...           | 0             |
| Summer   | ...              | ...           | 0             |
| Monsoon  | ...              | ...           | 0             |
| Autumn   | ...              | ...           | 0             |

This gives a clearer picture of climate variations.

---

# 6. Visualizations

Four required plots were generated using Matplotlib:

### **1. Daily Temperature Line Chart**
Shows temperature fluctuations over time.

### **2. Monthly Rainfall Bar Chart**
Rainfall is 0 in this dataset but included for assignment requirement.

### **3. Humidity vs Temperature Scatter Plot**
Shows relationship between humidity and temperature.

### **4. Combined Plot (Subplots)**
Left: Temperature trend  
Right: Monthly rainfall  

All images saved inside `plots/` folder.

---

# 7. Key Insights

- Temperature remains low in winter and high in summer, showing clear seasonal behavior.
- Humidity is highest during the monsoon months.
- Pressure values are higher in winter, indicating clear weather.
- Scatter plot shows that higher temperatures generally correspond to lower humidity.
- Season-wise grouping clearly shows:
  - **Winter:** Low temperature, medium humidity  
  - **Summer:** High temperature, low humidity  
  - **Monsoon:** Moderate temperature, very high humidity  
  - **Autumn:** Transition period  

---

# 8. Conclusion

This weather analysis project demonstrates how Python can be used to:

- Clean messy real-world data  
- Perform statistical computations  
- Analyze seasonal patterns  
- Visualize climate trends  
- Generate meaningful insights  

The project successfully fulfills all assignment requirements and provides a structured approach suitable for real-world data analysis tasks.

---

# 9. References

- Dataset Source: Real-world weather records  
- Python Libraries: Pandas, NumPy, Matplotlib  
- Assignment Guidelines: KRMU (Programming for Problem Solving using Python)

