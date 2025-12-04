# ------------------------------------------------------------
# Weather Data Visualizer
# Author: Adarsh Rathore
# Roll No: 2501410014
# Course: B.Tech CSE (Cyber Security)
# ------------------------------------------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# Load raw data
df = pd.read_csv("data/raw_weather.csv")
print("HEAD:\n", df.head())
print("\nColumns:", df.columns)
print("\nINFO:")
print(df.info())

# Cleaning
df['date'] = pd.to_datetime(df['date'], errors='coerce')
df = df.rename(columns={
    'meantemp': 'temperature',
    'humidity': 'humidity',
    'wind_speed': 'wind_speed',
    'meanpressure': 'pressure'
})

df['rainfall'] = 0
df['month'] = df['date'].dt.month
df['year'] = df['date'].dt.year
df.to_csv("data/cleaned_weather.csv", index=False)

print("\nCleaned Data Saved at data/cleaned_weather.csv")
print(df.head())

# Statistical Analysis
daily_mean = np.nanmean(df['temperature'])
daily_min = np.nanmin(df['temperature'])
daily_max = np.nanmax(df['temperature'])
daily_std = np.nanstd(df['temperature'])

print("\nDaily Temperature Stats:")
print("Mean:", daily_mean)
print("Min:", daily_min)
print("Max:", daily_max)
print("Std Dev:", daily_std)

monthly_stats = df.groupby('month')['temperature'].agg(['mean', 'min', 'max', 'std'])
print("\nMonthly Stats:\n", monthly_stats)

yearly_stats = df.groupby('year')['temperature'].agg(['mean', 'min', 'max', 'std'])
print("\nYearly Stats:\n", yearly_stats)

# Visualizations
os.makedirs("plots", exist_ok=True)

plt.figure(figsize=(10,4))
plt.plot(df['date'], df['temperature'])
plt.title("Daily Temperature Trend")
plt.xlabel("Date")
plt.ylabel("Temperature")
plt.tight_layout()
plt.savefig("plots/daily_temperature.png")
plt.close()

monthly_rain = df.groupby('month')['rainfall'].sum()
plt.figure(figsize=(8,4))
plt.bar(monthly_rain.index, monthly_rain.values)
plt.title("Monthly Rainfall Totals")
plt.xlabel("Month")
plt.ylabel("Rainfall")
plt.tight_layout()
plt.savefig("plots/monthly_rainfall.png")
plt.close()

plt.figure(figsize=(6,5))
plt.scatter(df['temperature'], df['humidity'])
plt.title("Humidity vs Temperature")
plt.xlabel("Temperature")
plt.ylabel("Humidity")
plt.tight_layout()
plt.savefig("plots/humidity_vs_temperature.png")
plt.close()

fig, axs = plt.subplots(1, 2, figsize=(14,5))
axs[0].plot(df['date'], df['temperature'])
axs[0].set_title("Daily Temperature Trend")
axs[0].set_xlabel("Date")
axs[0].set_ylabel("Temperature")

axs[1].bar(monthly_rain.index, monthly_rain.values)
axs[1].set_title("Monthly Rainfall")
axs[1].set_xlabel("Month")
axs[1].set_ylabel("Rainfall")

plt.tight_layout()
plt.savefig("plots/combined_plots.png")
plt.close()

print("\nPlots saved in /plots folder.")

# Grouping & Aggregation
monthly_group = df.groupby('month')[['temperature', 'humidity', 'rainfall']].mean()
print("\nMonthly Grouped Stats:\n", monthly_group)

def get_season(month):
    if month in [12, 1, 2]: return "Winter"
    if month in [3, 4, 5]: return "Summer"
    if month in [6, 7, 8, 9]: return "Monsoon"
    return "Autumn"

df['season'] = df['month'].apply(get_season)
season_group = df.groupby('season')[['temperature', 'humidity', 'rainfall']].mean()

print("\nSeason-wise Stats:\n", season_group)
