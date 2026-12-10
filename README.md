# Missing-Value-Imputation-Time-Features


📌 Project Overview

This project demonstrates missing value handling and time-based feature extraction using Python, Pandas, NumPy, and Matplotlib.

A dataset containing 250 rows across three sensors is generated. Fifteen readings are randomly replaced with missing values ("np.nan"). These missing values are repaired using sensor-wise median imputation.

The project also extracts the hour of the day from timestamps and visualizes the repaired readings.

🎯 Objectives

- Generate a 250-row DataFrame.
- Create data for three different sensors.
- Randomly introduce 15 missing values.
- Handle missing values using sensor-wise median imputation.
- Extract "hour_of_day" as a new feature.
- Visualize repaired sensor readings using Matplotlib.
- Highlight imputed points using distinct scatter markers.

🛠️ Technologies Used

- Python – Programming language
- Pandas – DataFrame creation and data manipulation
- NumPy – Numerical operations and missing values
- Matplotlib – Data visualization

⚙️ Implementation Steps

1. Data Generation: Generate 250 timestamps and sensor readings for three sensors.
2. Missing Value Creation: Randomly replace 15 readings with "np.nan".
3. Missing Value Identification: Identify missing readings using "isna()".
4. Median Imputation: Calculate the median separately for each sensor using "groupby()" and "transform()".
5. Time Feature Extraction: Extract the hour from timestamps using ".dt.hour".
6. Visualization: Plot the repaired readings of Sensor_1 and highlight the 15 imputed points using red cross markers.

📐 Mathematical Concept

Median:

The median is the middle value of a sorted dataset.

For an odd number of observations:

[
Median = X_{\frac{n+1}{2}}
]

For an even number of observations:

[
Median = \frac{X_{n/2}+X_{n/2+1}}{2}
]

Each sensor's missing readings are replaced with its own median.

📂 Project Structure

Missing-Value-Imputation-Time-Features/
│
├── missing_value_imputation.py
└── README.md

🚀 Installation and Execution

Install the required libraries:

pip install pandas numpy matplotlib

Run the Python program:

python missing_value_imputation.py

📊 Expected Output

The program produces:

- A DataFrame containing 250 rows.
- Three unique sensor IDs.
- 15 missing readings before imputation.
- Zero missing readings after imputation.
- A new "hour_of_day" column.
- A Matplotlib line plot showing Sensor_1's repaired readings.
- Fifteen imputed points highlighted with red cross markers.

📚 Learning Outcomes

- Understanding Pandas DataFrames.
- Handling missing values using "np.nan".
- Applying group-wise median imputation.
- Using "groupby()" and "transform()".
- Extracting time-based features.
- Visualizing repaired time-series data.

---

Assignment: 1.4
Project: Missing Value Imputation & Time Features
Language: Python
Libraries: Pandas, NumPy, Matplotlib
