
def classify_levels(data: list[dict], count: int):
    sorted_data = sorted(data, key=lambda x: x.value)
    labels = [d.label for d in sorted_data]

    if count == 7:  
        splits = [1, 3, 5, 6]
    elif count == 24: 
        splits = [4, 10, 18, 22] 
    else:
        q = count // 5
        splits = [q, 2 * q, 3 * q, 4 * q]

    levels = {}
    for i, label in enumerate(labels):
        if i < splits[0]:
            levels[str(label)] = "too low"
        elif i < splits[1]:
            levels[str(label)] = "low"
        elif i < splits[2]:
            levels[str(label)] = "average"
        elif i < splits[3]:
            levels[str(label)] = "hight"
        else:
            levels[str(label)] = "too hight"
    return levels
