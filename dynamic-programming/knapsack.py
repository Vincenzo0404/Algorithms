"""Dati n oggetti x1, . . . , xn aventi rispettivi pesi w1, . . . , wn e rispettivi valori v1, . . . , vn,
vogliamo inserire in uno zaino un sotto-insieme di tali oggetti in grado di massimizzare
il valore mantenendo il peso totale inferiore ad un limite W"""


def knapsack(items: list[tuple[int, int]], w: int) -> list[int]:
    n = len(items)
    # dp[i][j] = massimo valore ottenibile considerando i primi i elementi con spazio rimanente j
    dp = [[0 for _ in range(w + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = items[i - 1][0]
        value = items[i - 1][1]
        for j in range(1, w + 1):
            if weight > j:
                dp[i][j] = dp[i - 1][j]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - weight] + value)

    result = []
    j = w
    for i in range(n, 0, -1):
        if dp[i][j] > dp[i - 1][j]:
            result.append(i)
            j -= items[i - 1][0]
    return result


def knapsack_value(items, w, chosen):
    return sum(items[i - 1][1] for i in chosen)


def knapsack_weight(items, chosen):
    return sum(items[i - 1][0] for i in chosen)


# Caso base: nessun item
assert knapsack([], 10) == []

# Un solo item che entra
res = knapsack([(5, 10)], 5)
assert knapsack_value([(5, 10)], 5, res) == 10
assert knapsack_weight([(5, 10)], res) <= 5

# Un solo item che NON entra
res = knapsack([(7, 10)], 5)
assert res == []

# Più item che entrano tutti
items = [(1, 1), (2, 2), (3, 3)]
res = knapsack(items, 10)
assert knapsack_value(items, 10, res) == 6  # tutti
assert knapsack_weight(items, res) <= 10

# Caso in cui devo scegliere
#  (peso,valore): (3,60), (2,100), (4,120), W=5
items = [(3, 60), (2, 100), (4, 120)]
res = knapsack(items, 5)
assert knapsack_value(items, 5, res) == 160  # scelgo item1+item2
assert knapsack_weight(items, res) <= 5

# Caso con due soluzioni ottime
items = [(3, 50), (3, 50), (2, 30)]
res = knapsack(items, 5)
assert knapsack_value(items, 5, res) == 80  # o (1,3) oppure (2,3)
assert knapsack_weight(items, res) <= 5

# Capacità zero
assert knapsack([(1, 10), (2, 20)], 0) == []
