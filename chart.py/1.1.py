import matplotlib.pyplot as plt
students = ["Asha", "Ravi", "Meena", "Kiran", "Sita"]
marks = [78, 85, 92, 66, 88]
plt.bar(students, marks)
plt.title("Student Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.show()