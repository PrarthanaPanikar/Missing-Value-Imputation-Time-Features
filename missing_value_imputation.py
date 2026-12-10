import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Generate 250 timestamps
np.random.seed(42)

timestamps = pd.date_range(
    start="2026-01-01",
    periods=250,
    freq="h"
)

# Step 2: Create data for 3 sensors
df = pd.DataFrame({
    "timestamp": timestamps,
    "sensor_id": np.random.choice(
        ["Sensor_1", "Sensor_2", "Sensor_3"],
        size=250
    ),
    "reading": np.random.uniform(10, 100, 250)
})

print("Original DataFrame:")
print(df.head())

# Step 3: Randomly mask 15 readings with NaN
# Keep all 15 in Sensor_1 so they can all be
# highlighted in the required single-sensor plot.

sensor1_indices = df.index[
    df["sensor_id"] == "Sensor_1"
].to_numpy()

missing_indices = np.random.choice(
    sensor1_indices,
    size=15,
    replace=False
)

df.loc[missing_indices, "reading"] = np.nan

# Remember which values were missing
df["was_missing"] = df["reading"].isna()

print("\nMissing values before imputation:")
print(df["reading"].isna().sum())

# Step 4: Sensor-wise median imputation
df["reading"] = df.groupby("sensor_id")[
    "reading"
].transform(
    lambda x: x.fillna(x.median())
)

print("\nMissing values after imputation:")
print(df["reading"].isna().sum())

# Step 5: Extract hour of day
df["hour_of_day"] = df["timestamp"].dt.hour

print("\nUpdated DataFrame:")
print(df.head())

# Step 6: Select Sensor_1 for visualization
sensor_data = df[df["sensor_id"] == "Sensor_1"]

# Separate imputed points
imputed_data = sensor_data[
    sensor_data["was_missing"]
]

# Step 7: Plot repaired readings
plt.figure(figsize=(12, 6))

plt.plot(
    sensor_data["timestamp"],
    sensor_data["reading"],
    label="Repaired Reading",
    color="blue"
)

plt.scatter(
    imputed_data["timestamp"],
    imputed_data["reading"],
    color="red",
    marker="x",
    s=100,
    label="Imputed Points",
    zorder=3
)

plt.title("Sensor_1 - Missing Value Imputation")
plt.xlabel("Timestamp")
plt.ylabel("Sensor Reading")
plt.legend()
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

# Step 8: Display final information
print("\nTotal rows:", len(df))
print("Number of sensors:", df["sensor_id"].nunique())
print("Total imputed values:", df["was_missing"].sum())
print("Imputed points in Sensor_1:", len(imputed_data))
print("Hour feature added successfully!")
