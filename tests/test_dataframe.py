# tests/test_dataframe.py
from mypandas.dataframe import DataFrame

def test_mean():
    df = DataFrame({
        "age": [20, 30, 40]
    })
    assert df.mean("age") == 30