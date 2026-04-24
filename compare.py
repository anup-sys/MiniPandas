import pandas as pd
from mypandas import DataFrame

data = {
    "name": ["A", "B", "C"],
    "age": [20, 25, 30]
}

# Pandas
pdf = pd.DataFrame(data)

# Your library
mdf = DataFrame(data)

print("Pandas:")
print(pdf.head())

print("\nMyPandas:")
print(mdf.head())