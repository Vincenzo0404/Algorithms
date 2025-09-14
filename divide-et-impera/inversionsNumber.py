def inversions_number(arr: list[int]):
    n = len(arr)
    if n == 1 or n == 0:
        return 0, arr
    m = n // 2
    l_n, l_arr = inversions_number(arr[:m])
    r_n, r_arr = inversions_number(arr[m:])

    i = j = 0

    merged = []

    while i < len(l_arr) and j < len(r_arr):
        if l_arr[i] > r_arr[j]:
            r_n += len(l_arr) - i
            merged.append(r_arr[j])
            j += 1
        else:
            merged.append(l_arr[i])
            i += 1

    while i < len(l_arr):
        merged.append(l_arr[i])
        i += 1
    while j < len(r_arr):
        merged.append(r_arr[j])
        j += 1

    return l_n + r_n, merged


A = [6, 5, 4, 8]
inv_count, _ = inversions_number(A)
print(inv_count)  # Output: 3


A = [1, 2, 3, 4, 5]
inv_count, _ = inversions_number(A)
print(inv_count)  # Output atteso: 0

A = [1, 3, 5, 2, 4, 6]
inv_count, _ = inversions_number(A)
print(inv_count)  # Output atteso: 3
# Inversioni: (1,3), (2,3), (2,4)

A = []
inv_count, _ = inversions_number(A)
print(inv_count)  # Output atteso: 0

A = [1, 3, 5, 2, 4, 6]
inv_count, _ = inversions_number(A)
print(inv_count)  # Output atteso: 3
# Inversioni: (1,3), (2,3), (2,4)
