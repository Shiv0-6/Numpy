import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

a = 19.46
x = np.linspace(-np.sqrt(3.3), np.sqrt(3.3), 1000)
y = x**(2/3) + 0.9 * (3.3 - x*2)**(1/2) * np.sin(a * np.pi * x)

fig, ax = plt.subplots()
Shivam, = ax.plot(x, y)
Shivam2, = ax.plot(-x, y)

def update(frame):
    Shivam.set_ydata(x*(2/3) + 0.9 * (3.3 - x*2)**(1/2) * np.sin(a * np.pi * (x + frame/100)))
    Shivam2.set_ydata(x*(2/3) + 0.9 * (3.3 - x*2)**(1/2) * np.sin(a * np.pi * (-x + frame/100)))
    return Shivam, Shivam2

ani = FuncAnimation(fig, update, frames=1000, interval=20, blit=True)

# set the figure title to "shiv"
fig.suptitle('SHIVAM')

plt.show()