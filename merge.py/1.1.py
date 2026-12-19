import pandas as pd
employees = pd.DataFrame({
    "name": ["Divya", "Ravi", "Anil", "Sita"],
    "dept": ["IT", "HR", "IT", "Sales"],
})
departments = pd.DataFrame({
    "dept": ["IT", "HR", "Sales", "Finance"],
    "location": ["Hyderabad", "Vizag", "Chennai", "Pune"],
})
print(pd.merge(employees, departments, on="dept"))  