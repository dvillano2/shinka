import random

def get_points(prime):
    return list(range(p**3))

def get_subset(prime):
    size = random.randint(1, p**3)
    points = get_points(prime)
    turn random.sample(points, size)
