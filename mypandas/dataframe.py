# dataframe.py
class DataFrame:
    def __init__(self, data):
        self.data = data
        self.columns = list(data.keys())
        self.length = len(next(iter(data.values())))

    def head(self, n=5):
        return {col: vals[:n] for col, vals in self.data.items()}

    def __getitem__(self, key):
        return self.data[key]

    def get_row(self, index):
        return {col: self.data[col][index] for col in self.columns}

    def mean(self, column):
        values = self.data[column]
        return sum(values) / len(values)

    def filter(self, column, value):
        new_data = {col: [] for col in self.columns}

        for i in range(self.length):
            if self.data[column][i] == value:
                for col in self.columns:
                    new_data[col].append(self.data[col][i])

        return DataFrame(new_data)