"""Array con pozzo). Dato un array A di n elementi, un indice
i al suo interno `e detto ”pozzo” se si verifica che A[1] > . . . > A[i] < . . . <A[n].
Progettare un algoritmo di complessit`a O(log n) che, assumendo la sua
esistenza, trovi il pozzo di un array."""


def pozzo(arr):
    a, b = 0, len(arr) - 1
    while a < b:
        m = (a + b) // 2
        if arr[m] > arr[m + 1]:
            a = m + 1
        else:
            b = m

    return a


# Test 1: array semplice con pozzo centrale
arr1 = [5, 3, 1, 2, 4, 6]
print(pozzo(arr1))  # Output atteso: 2 (indice del minimo)

# Test 2: array con solo tre elementi
arr2 = [3, 1, 2]
print(pozzo(arr2))  # Output atteso: 1

# Test 3: pozzo all'inizio
arr3 = [1, 2, 3, 4, 5]  # tecnicamente qui il “pozzo” è indice 0
print(pozzo(arr3))  # Output atteso: 0

# Test 4: pozzo alla fine
arr4 = [5, 4, 3, 2, 1, 2]  # pozzo all'indice 4
print(pozzo(arr4))  # Output atteso: 4

# Test 5: array più grande
arr5 = [10, 8, 5, 3, 1, 2, 4, 6, 9]
print(pozzo(arr5))  # Output atteso: 4
