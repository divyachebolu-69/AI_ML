import numpy as np
import pandas as pd
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 5, 4, 5])
m = np.sum((x - x.mean()) * (y - y.mean())) / np.sum((x - x.mean()) ** 2)
c = y.mean() - m * x.mean()
print("86 basic -> slope:", round(m, 2), "intercept:", round(c, 2))