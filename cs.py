import matplotlib.pyplot as plt 
import seaborn as sns

#Build a list of squares using a plain for loop
numbers = [1, 2, 3, 4]
squares = []
for number in numbers:
    squares.append(number*number)

# Matplotlib : basic line chart
plt.figure()
plt.plot(numbers, squares, marker="o")
plt.title("Squares")
plt.xlabel("Number")
plt.ylabel("Square")


#seaborn bar chart
plt.figure()
sns.barplot(x=numbers, y=squares)
plt.title("squares (seaborn)")
plt.show()