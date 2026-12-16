import numpy as np
import pandas as pd
df = pd.DataFrame({
    "name": ["Divya", "Ravi", "Anil"],
    "salary": [50000, 42000, np.nan],
})
print(df["name"])
print(df[["name", "salary"]])