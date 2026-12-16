import numpy as np
import pandas as pd
df = pd.read_csv("employees.csv")
print(df["name"])
print(df[["name", "salary"]])