import pandas as pd
df = pd.DataFrame({
    "name": ["Ravi", "Anil", "Ravi", "Sita"],
    "age": [29, 31, 29, 27],
})
print(df.duplicated().sum())   
print(df.drop_duplicates())