import pandas as pd
df = pd.DataFrame({
    "name": ["Divya", "Ravi", "Anil", "Sita", "Kiran", "Meena"],
    "dept": ["IT", "HR", "IT", "Sales", "HR", "IT"],
    "salary": [50000, 42000, 48000, 38000, 45000, 61000],
    "age": [24, 29, 31, 27, 27, 35],
})
result = df.groupby("dept").agg(
    employees=("name", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max"),
    avg_age=("age", "mean"),
).reset_index()
print(result)
print(result[result["avg_salary"] > 45000])  
print(result.sort_values("avg_salary", ascending=False))