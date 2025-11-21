
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("DataPreprocessing\Assignment3\student_scores.csv")
print("Shape of dataset:", data.shape)

print("\nFirst 5 rows:")
print(data.head())
print("\nColumns:")
print(data.columns.to_list())
print("\nData Types:")
print(data.dtypes)

print("\nInfo about dataset:")
print(data.info())
print("\nSummary Statistics:")
print(data.describe())


subject_cols = ["Math Score", "English Score", "Science Score"]
print("\nAverage Subject Scores:")
print(data[subject_cols].mean())


selected = data[["Name", "Math Score", "Graduated"]]
print("\nSelected Columns (Name, Math Score, Graduated):")
print(selected.head())

filtered = data[(data["Math Score"] > 85) & (data["Science Score"] < 75) & (data["Graduated"] == True)]
print("\nFiltered Rows (Math > 85, Science < 75, Graduated):")
print(filtered)



data["Average Score"] = data[subject_cols].mean(axis=1)

data["Passing Status"] = data["Average Score"] >= 50

print("\nData with New Columns (Average Score & Passing Status):")
print(data.head())

avg_math_by_gender = data.groupby("Gender")["Math Score"].mean()
print("\nAverage Math Score by Gender:")
print(avg_math_by_gender)

graduated_counts = data["Graduated"].value_counts()
print("\nGraduated Value Counts:")
print(graduated_counts)


data.to_csv("students_summary.csv", index=False)
print("\nFinal DataFrame saved as 'students_summary.csv'")
avg_scores = data[subject_cols].mean()
avg_scores.plot(kind="bar", title="Average Subject Scores")
plt.ylabel("Average Score")
plt.show()
