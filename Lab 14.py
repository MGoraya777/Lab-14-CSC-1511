import matplotlib.pyplot as plt 

x_values = []
y_values = []

for i in range (-100, 101):
    x = i / 10.0
    y = x ** 3
    x_values.append(x)
    y_values.append(y)

plt.figure(figsize=(10, 10))
plt.plot(x_values, y_values, color='blue', linewidth = 1)
plt.title('y=x^3')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True)
