"""Consideriamo i file f1, . . . , fn aventi dimensione rispettiva s1, . . . , sn e un disco di
capacità C. Vogliamo scegliere un sotto-insieme di file che massimizzi lo spazio occupato
sul disco, senza superare la capacità massima C."""


def disc(files: list[int], c: int) -> list[int]:
    n = len(files)

    dp = [
        [0 for _ in range(c + 1)] for _ in range(n + 1)
    ]  # matrice (n+1)x(c+1), dp[k][c] = massimo spazio occupabile da un sottoinsieme dei primi k file su un disco di dimensione c

    for i in range(1, n + 1):
        for j in range(1, c + 1):
            cost = files[i - 1]
            # se il costo dell'elemento corrente supera lo spazio disponibile non posso metterlo, e considero il meglio dal passo precedente
            if cost > j:
                dp[i][j] = dp[i - 1][j]
            # altrimenti scelgo il massimo tra metterlo (+cost) con lo spazio rimanente massimizzato (dp[i-1][j-cost]) oppure non metterlo e rimanere col passo precedente
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - cost] + cost)

    result = []
    i, j = n, c
    while i > 0 and j > 0:
        # se ho preso l'elemento i-esimo
        if dp[i][j] > dp[i - 1][j]:
            result.append(i)
            j -= files[i - 1]
        i -= 1
    return result


# Funzione brute-force per il corretto valore ottimo (solo per test)
def optimal_sum_bruteforce(files, c):
    n = len(files)
    best = 0
    for mask in range(1 << n):
        s = 0
        for i in range(n):
            if (mask >> i) & 1:
                s += files[i]
        if s <= c and s > best:
            best = s
    return best


def verify_instance(files, c):
    res = disc(files, c)
    n = len(files)
    errors = []
    if any(not isinstance(x, int) for x in res):
        errors.append("Result contains non-int values.")
    if len(set(res)) != len(res):
        errors.append("Result contains duplicate indices.")
    if any(x < 1 or x > n for x in res):
        errors.append("Result contains index out of valid range 1..n.")
    total = sum(files[i - 1] for i in res) if res else 0
    opt = optimal_sum_bruteforce(files, c)
    if total > c:
        errors.append(f"Selected total {total} exceeds capacity {c}.")
    if total != opt:
        errors.append(f"Selected total {total} is not optimal (optimal={opt}).")
    return (
        len(errors) == 0,
        {
            "files": files,
            "c": c,
            "res_indices": res,
            "res_sizes": [files[i - 1] for i in res],
            "total": total,
            "optimal": opt,
            "errors": errors,
        },
    )


# Alcuni test deterministici
cases = [
    ([], 10),
    ([1, 2, 3], 10),
    ([5], 5),
    ([7], 5),
    ([3, 4, 5], 7),
    ([3, 4, 5, 6], 10),
    ([6, 7, 4, 3], 10),
    ([1, 2, 3], 0),
    ([8, 9, 10], 5),
    ([2, 2, 2, 2], 4),
]

for files, c in cases:
    ok, info = verify_instance(files, c)
    assert ok, info

# 200 test random (n <= 12) contro brute-force
import random

random.seed(42)
for _ in range(200):
    n = random.randint(0, 12)
    files = [random.randint(1, 15) for _ in range(n)]
    c = random.randint(0, sum(files) if files else 0)
    ok, info = verify_instance(files, c)
    assert ok, info

print("Tutti i test sono passati.")
