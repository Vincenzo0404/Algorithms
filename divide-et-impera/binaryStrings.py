"""Data una stringa binaria di lunghezza n, vogliamo trovare il numero delle sue sotto-
stringhe che cominciano con 0 e finiscono con 1.

Progettare un algoritmo divide et impera che risolva il problema in O(n log n)"""


def binary_strings(string: str):
    n = len(string)
    if n == 0 or n == 1:
        return 0
    m = n // 2
    n_l = binary_strings(string[:m])
    n_r = binary_strings(string[m:])

    zeros = ones = 0
    for i in range(n):
        if string[i] == "0" and i < m:
            zeros += 1
        if string[i] == "1" and i >= m:
            ones += 1
    return zeros * ones + n_l + n_r


print(binary_strings("00101"))  # → output atteso: 5
print(binary_strings("0110"))  # → output atteso: 2
print(binary_strings("000"))  # → output atteso: 0
print(binary_strings("111"))  # → output atteso: 0
print(binary_strings("01"))  # output atteso: 1
print(binary_strings("10"))  # output atteso: 0
print(binary_strings("0"))  # output atteso: 0
print(binary_strings("1"))  # output atteso: 0
print(binary_strings("0011"))  # output atteso: 4
print(binary_strings("0101"))  # output atteso: 3
print(binary_strings("1001"))  # output atteso: 2
print(binary_strings("01101"))  # output atteso: 4
print(binary_strings("10101"))  # output atteso: 3
