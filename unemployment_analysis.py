import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================
# Load Dataset
# ==========================
df = pd.read_csv("dataset/Unemployment in India.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

print("First 5 Rows")
print(df.head())

print("\nShape")
print(df.shape)

print("\nColumns")
print(df.columns)

print("\nInformation")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

print("\nStatistical Summary")
print(df.describe())

# ==========================
# Data Cleaning
# ==========================
df = df.dropna()

df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

print("\nDataset after Cleaning")
print(df.shape)

# ===========================================================
# Graph 1 : Rural vs Urban Data Count
# ===========================================================

plt.figure(figsize=(6,4))

sns.countplot(x="Area", data=df)

plt.title("Rural vs Urban Data Count")

plt.savefig("images/rural_vs_urban_count.png", dpi=300, bbox_inches="tight")

plt.show()

# ===========================================================
# Graph 2 : Top 10 Regions by Average Unemployment Rate
# ===========================================================

plt.figure(figsize=(12,6))

top = (
    df.groupby("Region")["Estimated Unemployment Rate (%)"]
      .mean()
      .sort_values(ascending=False)
      .head(10)
)

sns.barplot(x=top.values, y=top.index)

plt.title("Top 10 Regions by Average Unemployment Rate")

plt.xlabel("Average Unemployment Rate (%)")

plt.savefig("images/top10_regions_unemployment.png", dpi=300, bbox_inches="tight")

plt.show()

# ===========================================================
# Graph 3 : Monthly Average Unemployment Trend
# ===========================================================

plt.figure(figsize=(14,6))

monthly = (
    df.groupby("Date")["Estimated Unemployment Rate (%)"]
      .mean()
)

plt.plot(monthly.index, monthly.values, marker="o")

plt.title("Monthly Average Unemployment Rate in India")

plt.xlabel("Date")

plt.ylabel("Unemployment Rate (%)")

plt.grid(True)

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("images/monthly_unemployment_trend.png", dpi=300, bbox_inches="tight")

plt.show()

# ===========================================================
# Graph 4 : Average Unemployment Rate (Rural vs Urban)
# ===========================================================

plt.figure(figsize=(6,5))

sns.barplot(
    data=df,
    x="Area",
    y="Estimated Unemployment Rate (%)",
    estimator="mean"
)

plt.title("Average Unemployment Rate: Rural vs Urban")

plt.savefig("images/average_unemployment_by_area.png", dpi=300, bbox_inches="tight")

plt.show()

# ===========================================================
# Graph 5 : COVID-19 Impact on Unemployment
# ===========================================================

covid = df[
    (df["Date"] >= "2020-03-01") &
    (df["Date"] <= "2020-06-30")
]

plt.figure(figsize=(14,6))

sns.lineplot(
    data=covid,
    x="Date",
    y="Estimated Unemployment Rate (%)",
    marker="o"
)

plt.title("Unemployment During COVID-19")

plt.xlabel("Date")

plt.ylabel("Estimated Unemployment Rate (%)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("images/covid19_unemployment_impact.png", dpi=300, bbox_inches="tight")

plt.show()