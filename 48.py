import matplotlib.pyplot as plt

# Data
students = ['Mahek', 'Arjun', 'Piyu', 'Krish']
marks = [95, 90, 75, 95]

# Line Chart
plt.plot(students, marks, marker='o')
plt.title("Line Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

plt.bar(students, marks)
plt.title("Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Histogram
plt.hist(marks, bins=5)
plt.title("Histogram")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# Pie Chart
plt.pie(marks, labels=students, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()

