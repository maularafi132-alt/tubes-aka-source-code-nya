def binary_search_iteratif(data, target, key):
    low = 0
    high = len(data) - 1

    while low <= high:
        mid = low + (high - low) // 2
        val = data[mid][key]

        if val == target:
            return mid
        elif val < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def binary_search_rekursif(data, target, key, low, high):
    if low > high:
        return -1

    mid = low + (high - low) // 2
    val = data[mid][key]

    if val == target:
        return mid
    elif val < target:
        return binary_search_rekursif(data, target, key, mid + 1, high)
    else:
        return binary_search_rekursif(data, target, key, low, mid - 1)
