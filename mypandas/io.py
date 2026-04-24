# io.py
import csv
from .dataframe import DataFrame

def read_csv(file):
    with open(file) as f:
        reader = csv.DictReader(f)
        data = {}

        for row in reader:
            for key, value in row.items():
                data.setdefault(key, []).append(value)

    return DataFrame(data)