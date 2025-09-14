"""Sia A un array ordinato di n interi con n dispari dove ogni valore in A occorre
esattamente due volte tranne uno. Progettare un algoritmo che in O(log n) trovi il valore

presente una sola volta in A."""


def find_single(arr, a=0, b=None):
    if b is None:
        b = len(arr) - 1
    n = b - a + 1
    if n <= 2:
        return arr[a]
    m = (a + b) // 2
    m -= m % 2
    if arr[m + 1] == arr[m]:
        return find_single(arr, m + 2, b)
    return find_single(arr, a, m)


# Test 1: singolo in mezzo
arr1 = [1, 1, 2, 3, 3, 4, 4]
print(find_single(arr1))  # Output atteso: 2

# Test 2: singolo all'inizio
arr2 = [0, 1, 1, 2, 2, 3, 3]
print(find_single(arr2))  # Output atteso: 0

# Test 3: singolo alla fine
arr3 = [1, 1, 2, 2, 3, 3, 4]
print(find_single(arr3))  # Output atteso: 4

# Test 4: singolo in mezzo con valori più grandi
arr4 = [10, 10, 20, 30, 30, 40, 40]
print(find_single(arr4))  # Output atteso: 20

# Test 5: array con un solo elemento
arr5 = [7]
print(find_single(arr5))  # Output atteso: 7
