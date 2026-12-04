import pandas as pd
import numpy as np

data = {
    'Name': ['Mahek', 'Arjun', 'Priya', 'Krish'],
    'Age': [21, np.nan, 24, 23],
    'Marks': [95, 90, np.nan, 95]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)
# Remove missing values
print("\nAfter dropna():")
print(df.dropna())

# Fill missing values
print("\nAfter fillna():")
print(df.fillna(0))

