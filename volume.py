def calculate_volume(length, width, height):
    if length <= 0 or width <= 0 or height <= 0:
        raise ValueError("Dimensions must be positive")
    return length * width * height


def calculate_total_volume(items):
    return sum(calculate_volume(*item) for item in items)