import pandas as pd

data = pd.read_csv("DataPreprocessing\Assignment2\student_scores.csv")
print(data.head())
print("here are the columns")
print(data.columns)

print(data[['Student', 'AI_Score']])
print(data[['Student', 'AI_Score']].head(3))

data = data.rename(columns={"Python_Score": "Coding_Score"})
print(data.dtypes)
