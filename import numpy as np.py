import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

t = np.linspace(0, 2*np.pi, 100)
x = np.sin(t)
y = np.cos(t)
z = t / (2*np.pi)

point, = ax.plot([], [], [], 'ro')

def init():
    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.set_zlim(0, 1)
    return point,

def update(frame):
    point.set_data(x[frame], y[frame])
    point.set_3d_properties(z[frame])
    return point,

ani = FuncAnimation(fig, update, frames=len(t), init_func=init, blit=True)
plt.show()
