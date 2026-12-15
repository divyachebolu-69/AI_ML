import pandas as pd
import numpy as np
data = {
    "id": [1, 2, 3, 4, 5, 6, 7, 8],
    "name": ["Divya", "Ravi", "Anil", "Sita", "Kiran", "Meena", "Ravi", "Anil"],
    "dept": ["IT", "HR", "IT", "Sales", "HR", "IT", "HR", "IT"],
    "salary": [50000, 42000, np.nan, 38000, 45000, 61000, 42000, np.nan],
    "age": [24, 29, 31, np.nan, 27, 35, 29, 31],
}
pd.DataFrame(data).to_csv("employees.csv", index=False)