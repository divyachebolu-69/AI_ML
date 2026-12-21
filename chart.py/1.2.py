import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.DataFrame({
    "Student": ["Asha", "Ravi", "Meena", "Kiran", "Sita"],
    "Maths": [78, 85, 92, 66, 88],
    "Science": [82, 79, 95, 70, 84]
})
x = np.arange(len(df))
width = 0.35
plt.figure(figsize=(8, 5))
plt.bar(x - width / 2, df["Maths"], width, label="Maths", color="skyblue")
plt.bar(x + width / 2, df["Science"], width, label="Science", color="orange")
plt.xticks(x, df["Student"])
plt.title("Marks by Subject")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.legend()
plt.show()