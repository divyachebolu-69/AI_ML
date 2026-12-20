import pandas as pd
import matplotlib.pyplot as plt
df = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "ProductA": [200, 250, 300, 280, 350, 400],
    "ProductB": [150, 180, 220, 260, 240, 310]
})
plt.figure(figsize=(8, 5))
plt.plot(df["Month"], df["ProductA"], marker="o", color="blue", linestyle="-", label="Product A")
plt.plot(df["Month"], df["ProductB"], marker="s", color="green", linestyle="--", label="Product B")
plt.title("Monthly Sales Comparison")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.legend()
plt.show()