import pandas as pd
marks = {'Maths': 85, 'Physics':78, 'Chemistry': 98}
s1 = pd.Series(marks, name = 'marks')
print(s1)
s2 = pd.Series([1, 2, 3], index = ['a', 'b', 'c'],dtype = 'float64')
print(s2)
import numpy as np
s3 = pd.Series(np.arange(5, 25,5))
print(s3)