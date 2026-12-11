import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

# Physical and grid parameters
alpha = 0.01  # Thermal diffusivity
L = 1.0  # Domain size (square [0, L] x [0, L])
N = 50  # Number of grid points per axis
dx = L / (N - 1)
dt = 0.2 * dx**2 / (4 * alpha)  # CFL stability condition (<= dx^2 / (4*alpha))

# Initial temperature field (0 everywhere, hot patch in the center)
u = np.zeros((N, N))
u[N // 3 : 2 * N // 3, N // 3 : 2 * N // 3] = 100.0

# Matplotlib figure setup
fig, ax = plt.subplots()
im = ax.imshow(u, cmap="hot", vmin=0, vmax=100, origin="lower", extent=[0, L, 0, L])
plt.colorbar(im, ax=ax, label="Temperature (°C)")
ax.set_title("2D Heat Equation")


def update(_frame):
  global u
  for _ in range(10):  # Advance multiple time steps per frame to speed up animation
    laplacian = u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] - 4 * u[1:-1, 1:-1]
    u[1:-1, 1:-1] += alpha * dt / dx**2 * laplacian
    # Dirichlet boundary conditions (edges fixed at 0 °C)
    u[0, :] = u[-1, :] = u[:, 0] = u[:, -1] = 0.0
  im.set_data(u)
  return [im]


ani = FuncAnimation(fig, update, frames=150, interval=30, blit=True)
plt.tight_layout()
plt.show()