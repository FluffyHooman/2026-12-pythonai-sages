def set_position(x, y):
    new_x = min(X_MAX, max(X_MIN, x))
    new_y = min(Y_MAX, max(Y_MIN, y))
    return new_x, new_y