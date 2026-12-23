import matplotlib.pyplot as plt
years = [2020, 2021, 2022, 2023]
dataset1 = [100, 120, 140, 160]
dataset2 = [90, 130, 135, 180]
plt.plot(years, dataset1, label="Dataset 1")
plt.plot(years, dataset2, label="Dataset 2")
plt.title("Dataset Comparison")
plt.xlabel("Year")
plt.ylabel("Value")
plt.legend()
plt.show()