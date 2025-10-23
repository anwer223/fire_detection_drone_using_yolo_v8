import random

def get_weather():
    directions = ['N', 'S', 'E', 'W']
    return {
        "wind_direction": random.choice(directions),
        "humidity": round(random.uniform(0.2, 0.6), 2)
    }
