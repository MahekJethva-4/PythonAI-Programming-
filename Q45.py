import pandas as pd

data = {
    'Name': ['Mahek', 'Komal', 'Monika', 'Hetvi'],
    'Age': [21, 21, 21, 21],
    'Marks': [95, 90, 95, 90]
}

df = pd.DataFrame(data)

print("DataFrame:")
print(df)

print("\nFirst 2 Records:")
print(df.head(2))

print("\nStatistical Information:")
print(df.describe())

print("\nAverage Marks:")
print(df['Marks'].mean())

print("\nMaximum Marks:")
print(df['Marks'].max())

print("\nMinimum Marks:")
print(df['Marks'].min())

print("\nTotal Records:")
print(df.shape)




