import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots(figsize=(8, 8))
ax.set_aspect('equal')
ax.axis('off')
ax.set_facecolor('#fff0f5')  # Light pink background

t = np.linspace(0, 2*np.pi, 1000)

# Heart layers
heart1, = ax.plot([], [], color='#ff1493', lw=5)
heart2, = ax.plot([], [], color='#ff69b4', lw=4)
heart3, = ax.plot([], [], color='#ffc0cb', lw=3)

# Text
love_text = ax.text(
    0, 0,
    "I Love You ❤️",
    fontsize=22,
    color='deeppink',
    ha='center',
    va='center',
    fontweight='bold'
)

# Falling flower petals
n_petals = 40
petal_x = np.random.uniform(-20, 20, n_petals)
petal_y = np.random.uniform(-20, 20, n_petals)

petals = ax.scatter(
    petal_x,
    petal_y,
    s=80,
    c='pink',
    marker='o',
    alpha=0.7
)

# Rose emojis in corners
ax.text(-18, 18, "🌹", fontsize=40)
ax.text(18, 18, "🌹", fontsize=40)
ax.text(-18, -18, "🌹", fontsize=40)
ax.text(18, -18, "🌹", fontsize=40)

def heart(scale):
    x = scale * 16 * np.sin(t)**3
    y = scale * (
        13*np.cos(t)
        - 5*np.cos(2*t)
        - 2*np.cos(3*t)
        - np.cos(4*t)
    )
    return x, y

def update(frame):
    pulse = 1 + 0.08*np.sin(frame * 0.2)

    x1, y1 = heart(1.0 * pulse)
    x2, y2 = heart(0.8 * pulse)
    x3, y3 = heart(0.6 * pulse)

    heart1.set_data(x1, y1)
    heart2.set_data(x2, y2)
    heart3.set_data(x3, y3)

    # Animate text
    love_text.set_fontsize(22 + 3*np.sin(frame * 0.2))

    # Falling petals
    global petal_y
    petal_y -= 0.2

    for i in range(len(petal_y)):
        if petal_y[i] < -20:
            petal_y[i] = 20

    petals.set_offsets(np.column_stack((petal_x, petal_y)))

    return heart1, heart2, heart3, love_text, petals

ax.set_xlim(-20, 20)
ax.set_ylim(-20, 20)

ani = FuncAnimation(
    fig,
    update,
    frames=300,
    interval=50,
    blit=True
)

plt.show()

# Save GIF
# from matplotlib.animation import PillowWriter
# ani.save("romantic_love.gif", writer=PillowWriter(fps=20))