"""Data una sequenza di interi X, definiamo una sotto-sequenza di X come lecita se essa

non contiene elementi di X consecutivi. Definiamo inoltre come valore della sotto-
sequenza la somma dei suoi elementi.

Ad esempio, per X = [5, −3, 4, 11, 2], le sotto-sequenze [5, _, 4, _, 2] e [_, −3, _, _, 2]
sono lecite, mentre [5, _, 4, 11, _] non è lecita. Inoltre, il valore della sotto-sequenza
[5, _, 4, _, 2] è 11.
Dare lo pseudocodice di:
1. Un algoritmo che, data una sequenza X in input, restituisca in O(n) il massimo
valore possibile per le sue sotto-sequenze lecite.

2. Un algoritmo che, data la sequenza X in input, restituisca in O(n) una sotto-
sequenza lecita di valore massimo

Ad esempio, per X = [5, −3, 4, 11, 2] una sotto-sequenza di valore massimo è [5, _, _,
11, _], avente valore pari a 16"""


def seq(X):
    n = len(X)
    if n == 0:
        return []
    if n == 1:
        return [X[0]] if X[0] > 0 else []

    dp = [0] * n
    dp[0] = max(0, X[0])
    dp[1] = max(X[0], X[1])

    for i in range(2, n):
        dp[i] = max(dp[i - 1], dp[i - 2] + X[i])


def test_seq(seq_func):
    print("Test 1:", seq_func([5, -3, 4, 11, 2]), "→ atteso: 16")
    print("Test 2:", seq_func([3, 2, 7, 10]), "→ atteso: 13")
    print("Test 3:", seq_func([-5, -1, -3, -4]), "→ atteso: 0")
    print("Test 4a:", seq_func([7]), "→ atteso: 7")
    print("Test 4b:", seq_func([-2]), "→ atteso: 0")
    print("Test 5:", seq_func([4, -2, 3, -1, 5]), "→ atteso: 12")
    print("Test 6:", seq_func([5, 1, 1, 5]), "→ atteso: 10")
    print("Test 7:", seq_func([100, 1, 100]), "→ atteso: 200")


test_seq(seq)
