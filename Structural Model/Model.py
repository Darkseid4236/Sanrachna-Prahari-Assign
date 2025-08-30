import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection, Line3DCollection

# Define sensor coordinates
sensor_coords = {
    1: (0, 0.2, 0),  2: (0.6, 0.2, 0),  3: (0, 0, 0),  4: (0.6, 0, 0),
    5: (0, 0.2, 0.5), 6: (0.6, 0.2, 0.5), 7: (0, 0, 0.5), 8: (0.6, 0, 0.5),
    9: (0, 0.2, 1), 10: (0.6, 0.2, 1), 11: (0, 0, 1), 12: (0.6, 0, 1),
    13: (0, 0.2, 1.5), 14: (0.6, 0.2, 1.5), 15: (0, 0, 1.5), 16: (0.6, 0, 1.5)
}

# Define structure edges
edges = [
    (1, 2), (1, 3), (2, 4), (3, 4),
    (5, 6), (5, 7), (6, 8), (7, 8),
    (9, 10), (9, 11), (10, 12), (11, 12),
    (13, 14), (13, 15), (14, 16), (15, 16),
    (1, 5), (2, 6), (3, 7), (4, 8),
    (5, 9), (6, 10), (7, 11), (8, 12),
    (9, 13), (10, 14), (11, 15), (12, 16)
]

# Create figure
fig = plt.figure(figsize=(6, 8))
ax = fig.add_subplot(111, projection='3d')

# Plot edges
for edge in edges:
    p1, p2 = sensor_coords[edge[0]], sensor_coords[edge[1]]
    ax.plot([p1[0], p2[0]], [p1[1], p2[1]], [p1[2], p2[2]], 'k-', linewidth=1)

# Plot sensors
for idx, (x, y, z) in sensor_coords.items():
    ax.scatter(x, y, z, color='red', s=50)
    ax.text(x, y, z, f'S{idx}', fontsize=10, color='black')

# Labels and formatting
ax.set_xlabel('X (m)')
ax.set_ylabel('Y (m)')
ax.set_zlabel('Z (m)')
ax.set_title('3D Structural Model with Sensors')

plt.show()
