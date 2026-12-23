#Non linear equations solutions
#Bisection method

def my_bisection(f, a, b, tol):
    if f(a) * f(b) > 0 :
        raise ValueError("f(a) and f(b) must have opposite signs")
    for step in range(1, 101):
        midpoint = (a + b)/2
        value = f(midpoint)
        print(step, "midpoint = ", midpoint, "f(midpoint) = ", value)

        #close enough to zero ?, then we're done
        if abs(value) < tol :
            return midpoint
        #keep the half where the sign changes
        if f(a) * value < 0:
            b = midpoint
        else:
            a = midpoint

def f(x):
    return x**2 + x - 6
root = my_bisection (f, 0, 5, 0.1)
print("Approximate root : ", root)


import matplotlib.pyplot as plt 
def f(x):
    return x**2 + x - 6
def my_bisection(f, a, b, tol):
    if f(a) * f(b) > 0:
        raise ValueError("f(a) and f(b) must have opposite signs")
    midpoints = [] #remember every midpoint so we can plot them 

    for step in range(100):
        midpoint = (a+b)/2
        midpoints.append(midpoint)

        #close enough to zero? terminate
        if abs(f(midpoint)) < tol:
            return midpoint, midpoints
        #keep the half where the sign changes
        if f(a) * midpoint < 0:
            b = midpoint
        else:
            a = midpoint
    return midpoint, midpoints

root, midpoints = my_bisection(f, 0, 5, 0.1)

#Building the curve with a plain loop
x_values = []
y_values = []
x = -4.0
while x <= 5:
    x_values.append(x)
    y_values.append(f(x))
    x = x + 0.10

plt.figure(figsize = (8,5))
plt.plot(x_values, y_values, label="f(x) = x^2 + x + 6")
plt.axhline(0, color = "black", linewidth = 1) #the x-axis

#plot each midpoint on the curve and labelling its step number
step_number = 1
for midpoint in midpoints:
    plt.scatter(midpoint, f(midpoint), color = "orange", zorder = 3)
    plt.annotate(str(step_number), (midpoint, f(midpoint)), textcoords="offset points", xytext=(6, 6))
    step_number = step_number + 1

plt.scatter(root, f(root), color = "red", s=120, marker = "*", zorder=4, label="Approx. root = 1.9922" + str(round(root,4)))
plt.title("Bisection Method")
plt.xlabel("X")
plt.ylabel("f(X)")
plt.legend()
plt.grid(True)
plt.show()