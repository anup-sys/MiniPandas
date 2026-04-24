# 🐼 MiniPandas

A lightweight **Pandas-like data analysis library** built in Python.
This project is designed to understand the core concepts behind the popular Pandas library by implementing a simplified version of DataFrame operations.

---

## 🚀 Features

* 📊 DataFrame (2D tabular data structure)
* 📈 Series (1D data structure)
* 🔍 Column selection
* 🧪 Boolean filtering

  ```python
  df[df["age"] > 20]
  ```
* 📉 Basic aggregation (mean)
* 📂 CSV file reading
* 🧱 Clean modular structure

---

## 📁 Project Structure

```
mypandas/
│
├── mypandas/
│   ├── __init__.py
│   ├── dataframe.py
│   ├── series.py
│   ├── io.py
│   └── utils.py
│
└── tests/
    └── test_dataframe.py
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/anup-sys/MiniPandas.git
cd MiniPandas
```

### 2. Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install the package

```bash
pip install -e .
```

---

## 🧪 Usage Example

```python
from mypandas import DataFrame

data = {
    "name": ["A", "B", "C"],
    "age": [20, 25, 30]
}

df = DataFrame(data)

print(df)

# Column access
print(df["age"])

# Filtering
print(df[df["age"] > 20])
```

---

## 📊 Comparison with Pandas

```python
import pandas as pd
from mypandas import DataFrame

data = {"age": [10, 20, 30]}

pdf = pd.DataFrame(data)
mdf = DataFrame(data)

print(pdf[pdf["age"] > 15])
print(mdf[mdf["age"] > 15])
```

---

## 🧪 Running Tests

```bash
pytest
```

---

## 🎯 Purpose

This project is built for:

* Learning how Pandas works internally
* Understanding DataFrame abstractions
* Practicing Python package development
* Strengthening problem-solving and system design skills

---

## ⚡ Future Improvements

* `.loc` and `.iloc` indexing
* GroupBy operations
* Missing data handling (`fillna`, `dropna`)
* NumPy-based performance optimization
* Better display formatting

---

## 🤝 Contributing

Contributions are welcome!
Feel free to fork the repo and submit a pull request.

---

## 📜 License

This project is open-source and available under the MIT License.

---

## ⭐ Acknowledgement

Inspired by the powerful Python library **Pandas**.

---

## 👨‍💻 Author

**Anup**
GitHub: https://github.com/anup-sys
