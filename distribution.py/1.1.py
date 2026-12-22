import matplotlib.pyplot as plt
ages = [22, 25, 27, 30, 32, 35, 24, 28, 40, 45, 29, 31, 26, 38, 33]
plt.hist(ages, bins=5)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()