import numpy as np
import pandas as pd
df = pd.read_csv("employees.csv")
print(df.duplicated().sum())
print(df.drop_duplicates())