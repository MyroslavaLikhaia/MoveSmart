def select_transport(volume):
    if volume <= 0:
        raise ValueError("Volume must be positive")
    if volume <= 3:
        return "Small van"
    elif volume <= 10:
        return "Cargo van"
    return "Truck"


def estimate_trips(volume, capacity):
    if volume <= 0 or capacity <= 0:
        raise ValueError("Values must be positive")
    import math
    return math.ceil(volume / capacity)