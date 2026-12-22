import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
np.random.seed(42)
df = pd.DataFrame({"Age": np.random.normal(35, 10, 200).astype(int)})
plt.figure(figsize=(8, 5))
sns.histplot(df["Age"], bins=10, kde=True, color="purple")
plt.axvline(df["Age"].mean(), color="red", linestyle="--", label=f"Mean: {df['Age'].mean():.1f}")
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.legend()
plt.show()