import pandas as pd
employees = pd.DataFrame({
    "name": ["Divya", "Ravi", "Anil", "Sita", "Kiran"],
    "dept": ["IT", "HR", "IT", "Sales", "Admin"],
})
departments = pd.DataFrame({
    "dept": ["IT", "HR", "Sales", "Finance"],
    "location": ["Hyderabad", "Vizag", "Chennai", "Pune"],
})
print(pd.merge(employees, departments, on="dept", how="inner"))  # matching only
print(pd.merge(employees, departments, on="dept", how="left"))   # all employees
print(pd.merge(employees, departments, on="dept", how="outer"))  # everything
managers = pd.DataFrame({"department": ["IT", "HR"], "manager": ["Suresh", "Lakshmi"]})
print(pd.merge(employees, managers, left_on="dept", right_on="department", how="left"))
m = pd.merge(employees, departments, on="dept", how="left", indicator=True)
print(m[m["_merge"] == "left_only"])