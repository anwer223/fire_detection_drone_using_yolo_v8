import numpy as np

def spread_fire(grid, wind_direction='N', humidity=0.4):
    new_grid = grid.copy()
    rows, cols = grid.shape

    # Wind direction vector
    wind_map = {
        'N': (-1, 0),
        'S': (1, 0),
        'E': (0, 1),
        'W': (0, -1),
        'NE': (-1, 1),
        'NW': (-1, -1),
        'SE': (1, 1),
        'SW': (1, -1)
    }
    wind_dx, wind_dy = wind_map.get(wind_direction, (0, 0))

    directions = [(-1,0), (1,0), (0,-1), (0,1)]

    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 1:
                for dx, dy in directions:
                    ni, nj = i + dx, j + dy
                    if 0 <= ni < rows and 0 <= nj < cols and grid[ni][nj] == 0:
                        base_chance = 0.4
                        wind_bonus = 0.3 if (dx, dy) == (wind_dx, wind_dy) else 0.0
                        chance = (base_chance + wind_bonus) * (1 - humidity)
                        if np.random.rand() < chance:
                            new_grid[ni][nj] = 1
    return new_grid
