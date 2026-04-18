import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

# Parametri
a = 0.6
b = 0.4

def T(x, y, a, b):
    u = x + a*y**2
    v = b*x**2 + y
    return u, v

# Kreiraj figuru sa prostorom za slajdere
fig, ax = plt.subplots(figsize=(10, 8))
plt.subplots_adjust(bottom=0.25)  # Prostor za slajdere

# Inicijalni plot
def plot_transformation(a, b):
    ax.clear()
    
    # Vertikalne linije
    ys = np.linspace(-2, 2, 200)
    for x0 in np.linspace(-2, 2, 9):
        xs = np.full_like(ys, x0)
        ax.plot(xs, ys, color='red', linestyle='--')  # Originalna mreža
        u, v = T(xs, ys, a, b)
        ax.plot(u, v, color='blue')
    
    # Horizontalne linije
    xs = np.linspace(-2, 2, 200)
    for y0 in np.linspace(-2, 2, 9):
        ys = np.full_like(xs, y0)
        ax.plot(xs, ys, color='red', linestyle='--')  # Originalna mreža
        u, v = T(xs, ys, a, b)
        ax.plot(u, v, color='blue')
    
    ax.set_title("Transformacija mreže - Jakobijeva matrica")
    ax.set_xlabel("u")
    ax.set_ylabel("v")
    ax.axis("equal")
    ax.grid(True)

# Početni plot
plot_transformation(a, b)

# Definisanje prostora za slajdere
ax_a = plt.axes([0.2, 0.15, 0.6, 0.03])
ax_b = plt.axes([0.2, 0.1, 0.6, 0.03])

slider_a = Slider(ax_a, 'a', -1., 1.0, valinit=a, color='red')
slider_b = Slider(ax_b, 'b', -1., 1.0, valinit=b, color='green')

# Funkcija koja se poziva kada se slajder pomera
def update(val):
    a_val = slider_a.val
    b_val = slider_b.val
    plot_transformation(a_val, b_val)
    fig.canvas.draw_idle()

slider_a.on_changed(update)
slider_b.on_changed(update)

plt.show()