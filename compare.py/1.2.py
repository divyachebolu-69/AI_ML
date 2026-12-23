import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
np.random.seed(1)
df1 = pd.DataFrame({"Score": np.random.normal(60, 10, 100)})
df2 = pd.DataFrame({"Score": np.random.normal(70, 12, 100)})
fig, axes = plt.subplots(1, 3, figsize=(15, 4))
axes[0].hist(df1["Score"], bins=10, alpha=0.6, label="Dataset 1")
axes[0].hist(df2["Score"], bins=10, alpha=0.6, label="Dataset 2")
axes[0].set_title("Histogram")
axes[0].legend()
sns.boxplot(data=[df1["Score"], df2["Score"]], ax=axes[1])
axes[1].set_xticklabels(["Dataset 1", "Dataset 2"])
axes[1].set_title("Boxplot")
axes[2].bar(["Dataset 1", "Dataset 2"], [df1["Score"].mean(), df2["Score"].mean()], color=["skyblue", "orange"])
axes[2].set_title("Mean Comparison")
plt.tight_layout()
plt.show()