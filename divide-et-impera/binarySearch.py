def binarySearch(arr, target, a=0, b=None):
    if b is None:
        b = len(arr) - 1
    if a > b:
        return None
    m = (a + b) // 2
    if arr[m] == target:
        return m
    if arr[m] < target:
        return binarySearch(arr, target, m + 1, b)
    return binarySearch(arr, target, a, m - 1)


arr1 = [1, 3, 5, 7, 9, 11]
arr2 = [-10, -5, 0, 5, 10]

# Test 1: elemento presente
print(binarySearch(arr1, 7))  # Output atteso: 3
print(binarySearch(arr2, -5))  # Output atteso: 1

# Test 2: elemento non presente
print(binarySearch(arr1, 8))  # Output atteso: None
print(binarySearch(arr2, 6))  # Output atteso: None

# Test 3: primo e ultimo elemento
print(binarySearch(arr1, 1))  # Output atteso: 0
print(binarySearch(arr1, 11))  # Output atteso: 5
