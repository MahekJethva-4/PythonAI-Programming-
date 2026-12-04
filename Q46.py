import pandas as pd

# Read CSV file
df1 = pd.read_csv("student.csv")
print("DataFrame from CSV file:")
print(df1)

# Read Excel file
df2 = pd.read_excel("student1.xlsx")
print("\nDataFrame from Excel file:")
print(df2)
