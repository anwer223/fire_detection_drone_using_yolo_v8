import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import numpy as np
import matplotlib.pyplot as plt
from terrain_predictor.rule_based_model import spread_fire

def initialize_grid(size=10, fire_center=(5, 5)):
    grid = np.zeros((size, size), dtype=int)
    grid[fire_center] = 1  # Start fire in the center
    return grid

def visualize_fire_spread(steps=10, wind_direction='S', humidity=0.5):
    grid = initialize_grid()

    plt.ion()  # Interactive mode ON
    fig, ax = plt.subplots()

    for step in range(steps):
        ax.clear()
        ax.imshow(grid, cmap='hot', interpolation='nearest')
        ax.set_title(f"Step {step+1} | Wind: {wind_direction}, Humidity: {humidity}")
        plt.pause(0.5)

        grid = spread_fire(grid, wind_direction=wind_direction, humidity=humidity)

    plt.ioff()
    plt.show()

if __name__ == "__main__":
    # Customize inputs here
    visualize_fire_spread(steps=15, wind_direction='NE', humidity=0.2)
