"""Esercizio 4.10 (Stringa codificata). Un messaggio (costituito solo dalle 26
lettere A-Z) `e stato codificato in una stringa di cifre 0-9 utilizzato la seguente
mappatura:
′A′ → ”1” ′B′ → ”2” . . . ′Z′ → ”26”
Per decodificare il messaggio, tutte le cifre devono essere raggruppate e map-
pate alle lettere originali che le hanno generate. Tuttavia, potrebbero esservi
pi`u decodifiche possibili per una data stringa, tra cui alcune potrebbero essere
invalide.
Ad esempio, la stringa ”11106” pu`o essere decodificata come ”AAJF” (rag-
gruppandole come [1, 1, 10, 6]) oppure come ”KJF” (raggruppandole come
[11, 10, 6]), mentre il raggruppamento [1, 11, 06] `e invalido poich´e la codifica
”06” non `e generabile da alcuna lettera.
Progettare un algoritmo di complessitò O(n) che data in input la stringa S
contenente n cifre calcoli il numero di modi in cui sia possibile decodificarla."""


def func(message: str):
    n = len(message)
    dp = [0] * (n + 1)  # dp[i] numero di modi in cui decodificare la stringa fino a i
    dp[0] = 1
    dp[1] = 1
    for i in range(2, n + 1):
        if 10 <= int(message[i - 1 : i + 1]) <= 26:
            dp[i] += dp[i - 2]
        if message[i] != "0":
            dp[i] += dp[i - 1]
    return dp[n - 1]


print(func("11106"))
