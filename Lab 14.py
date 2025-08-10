import matplotlib.pyplot as plt 

x_values = []
y_values = []

for i in range (-100, 101):
    x = i / 10.0
    y = x ** 3
    x_values.append(x)
    y_values.append(y)

plt.figure(figsize=(8, 5))
plt.plot(x_values, y_values, color='blue', linewidth = 1)
plt.title('y=x^3')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)

plt.axhline(0, color = 'black', linewidth = 1)
plt.axvline(0, color = 'black', linewidth = 1)

plt.show()