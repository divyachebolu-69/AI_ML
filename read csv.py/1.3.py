import numpy as np
import pandas as pd
df = pd.read_csv("employees.csv", usecols=["id", "name", "salary"],
                 index_col="id", nrows=5)
print(df)
df.info()