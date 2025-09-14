"""Sia V un vettore di n elementi. Definiamo A come continuo se ∀i ∈ [1, n − 1] si
ha che |V [i + 1] − V [i]| ≤ 1. Inoltre, definiamo zero del vettore un indice k tale che
V [k] = 0
Dato un vettore V continuo di n ≥ interi tale che V [1] < 0 e V [n] > 0, si richiede
di:
1. Dimostrare che V contenga almeno uno zero
2. Progettare un algoritmo che in O(log n) trovi uno zero di V"""


def find_zero(arr, left=0, right=None):
    if right == None:
        right = len(arr) - 1

    n = right - left + 1
    m = (left + right) // 2

    if arr[m] == 0:
        return m
    if arr[m] < 0:
        return find_zero(arr, m + 1, right)
    return find_zero(arr, left, m - 1)


V = [-3, -2, -1, 0, 1, 2]
print(find_zero(V))  # Output atteso: 3

V = [-2, -1, 0, 0, 0, 1, 2]
print(find_zero(V))  # Output atteso: 2, 3 o 4 (uno qualunque va bene)

V = [-4, -3, -2, -1, 0, 1, 2, 3]
print(find_zero(V))  # Output atteso: 4

V = [-10] + list(range(-9, 11))  # da -10 a +10 con passo 1
print(find_zero(V))  # Output atteso: 10 (cioè V[10] == 0)
