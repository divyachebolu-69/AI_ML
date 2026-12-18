import pandas as pd
df = pd .DataFrame({
    "name": ["Divya", "Ravi", "Anil", "Sita", "Kiran", "Meena"],
    "dept": ["IT", "HR", "IT", "Sales", "HR", "IT"],
    "salary": [50000, 42000, 48000, 38000, 45000, 61000],
    "age": [24, 29, 31, 27, 27, 35],
})
print(df.groupby("dept")["salary"].mean())
print(df.groupby("dept")["salary"].sum())
print(df.groupby("dept").size())  