# utils.py

def classify_truck_by_shape(width, height):
    area = width * height
    aspect_ratio = width / height if height != 0 else 0

    if area < 25000 or aspect_ratio < 1.5:
        return None

    if area < 45000:
        return "small"
    elif area < 85000:
        return "medium"
    else:
        return "large"
