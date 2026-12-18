def select_transport(volume):
    if volume <= 3:
        return "Small van"
    elif volume <= 10:
        return "Cargo van"
    return "Truck"