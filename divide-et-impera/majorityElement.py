def majority(arr):
    length = len(arr)
    if length == 1:
        return arr[0]
    m = length // 2
    left_maj = majority(arr[:m])
    right_maj = majority(arr[m:])

    left_c = right_c = 0
    for i in range(length):
        if arr[i] == left_maj:
            left_c += 1
        if arr[i] == right_maj:
            right_c += 1

    maj = max((left_c, left_maj), (right_c, right_maj), key=lambda x: x[0])
    if maj[0] > m:
        return maj[1]
    else:
        return None


print(majority([1, 2, 1, 1, 3]))  # Output: 1
print(majority([1, 2, 3, 4]))  # Output: None
print(majority([5, 5, 5, 5]))  # Output: 5
print(majority([1, 2, 1, 2, 1]))  # Output: 1
