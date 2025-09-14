"""
Dati due interi positivi n ed m, definiamo come lecita una sequenza di interi che gode
delle seguenti tre proprietà:
1. La sequenza è lunga n
2. Gli elementi della sequenza sono interi tra 1 e m

3. L’elemento in posizione i tale che i ∈ (1, n] della sequenza è un divisore dell’elemento in posizione i − 1

Dare lo pseudocodice di un algoritmo che dati n ed m in input conti in O(nm^2) tutte
le sequenze lecite. Ad esempio per n = 3 e m = 4 l’algoritmo, l’output deve essere 13.
Difatti, le uniche sequenze lecite sono:
444 442 441 422 421 411 333 331 311 222 221 211 111
"""


def nseq(n: int, m: int):
    # dp[i][j] = #sequenze lunghe i che iniziano per j
    dp = [[0 for _ in range(m + 1)] for _ in range(n + 1)]

    for j in range(1, m + 1):
        dp[1][j] = 1

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            for k in range(1, m + 1):
                if j % k == 0:
                    dp[i][j] += dp[i - 1][k]

    return sum(dp[n][1:])


# --- Test 1: esempio della consegna ---
# n = 3, m = 4 → sequenze lecite = 13
assert nseq(3, 4) == 13

# --- Test 2: caso minimo ---
# n = 1, m = 1 → solo [1]
assert nseq(1, 1) == 1

# n = 1, m = 5 → sequenze lecite = 1,2,3,4,5
assert nseq(1, 5) == 5

# --- Test 3: n = 2, m = 2 ---
# sequenze lecite: 11, 12, 22, 21? attenzione proprietà divisore:
# elemento i deve dividere elemento i-1, quindi:
# sequenze valide: 11, 21, 22 → 3
assert nseq(2, 2) == 3

# --- Test 4: n = 2, m = 3 ---
# sequenze valide:
# 11 21 31 22 32 33 → ma solo quelle che rispettano divisore:
# 11 21 31 22 33 → 5
assert nseq(2, 3) == 5

# --- Test 5: n = 3, m = 2 ---
# sequenze lunghe 3, elementi 1 o 2:
# 111, 211, 221, 222 → 4
assert nseq(3, 2) == 4

# --- Test 6: n = 1, m = 10 ---
# lunghezza 1 → tutte lecite → 10
assert nseq(1, 10) == 10

print("Tutti i test superati!")
