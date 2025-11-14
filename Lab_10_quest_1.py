import matplotlib.pyplot as plt
import numpy as np
print("Малюю графік функції")
x = np.linspace(-15, 15, 500) 
y_sinc = np.sinc(x / np.pi)
y = x**2 + np.abs(y_sinc)
plt.figure(figsize=(10, 6))
plt.plot(x, y, 
         label='y = x² + |sin(x)/x|',
         color="red",
         linewidth=2)
plt.title('Графік функції', fontsize=15)
plt.xlabel('Вісь X', fontsize=12, color='blue')
plt.ylabel('Вісь Y', fontsize=12, color='blue')
plt.legend()
plt.grid(True)
plt.savefig('graph.png')
print("Графік збережено у файл 'graph.png'")