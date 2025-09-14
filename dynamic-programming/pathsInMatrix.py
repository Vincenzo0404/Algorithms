"""Data una matrice M ∈ Matn×n({0, 1}), vogliamo trovare il numero di diversi cammini
che partono dall’entrata (1, 1), ossia in alto a sinistra, fino all’entrata (n, n), ossia in
basso a destra.
In particolare, nel corso di un cammino, dalla generica entrata (i, j) ci si può spostare
solo verso l’entrata (i+1, j) o l’entrata (i, j +1), ossia solo verso il basso o verso destra.
Inoltre, all’interno di un cammino non è possibile attraversare le entrate contenenti un
1, ma solo quelle contenenti uno 0.
Ad esempio, per la seguente matrice

0 0 1 0
0 0 0 0
1 0 0 1
0 1 0 0

i cammini diversi validi sono 4:
• (1, 1) → (2, 1) → (2, 2) → (2, 3) → (3, 3) → (4, 3) → (4, 4)
• (1, 1) → (2, 1) → (2, 2) → (3, 2) → (3, 3) → (4, 3) → (4, 4)
• (1, 1) → (1, 2) → (2, 2) → (2, 3) → (3, 3) → (4, 3) → (4, 4)
• (1, 1) → (1, 2) → (2, 2) → (3, 2) → (3, 3) → (4, 3) → (4, 4)
Progettare un algoritmo che in O(n^2) trovi il numero di diversi cammini nella matrice M data in input.
"""

""" 
N.B. questo algoritmo scorre ogni cella dall'alto verso il bassoe  da sinistra a destra, e propaga il numero di cammini di ciascuna cella, in avanti sfruttando i suoi due
predecessori, quindi stiamo procedendo in ordine topologico, cosa che ci garantisce la correttezza dell'algoritmo. Se usassimo una coda e procedessimo con una bfs, dovremmo prima
assicurarci che stiamo visitando le celle in ordine topologico perciò diventerebbe inutilmente più complicato e quindi non conviene usare una coda
"""


def paths(m: list[list[int]]) -> int:

    if m[0][0] == 1:
        return 0

    n = len(m)
    dp = [[0 for _ in range(n)] for _ in range(n)]
    dp[0][0] = 1

    for i in range(n):
        for j in range(n):
            if m[i][j] == 1:
                continue
            if j > 0:
                dp[i][j] += dp[i][j - 1]
            if i > 0:
                dp[i][j] += dp[i - 1][j]

    return dp[n - 1][n - 1]


# Caso vuoto 1x1 senza ostacoli
assert paths([[0]]) == 1

# Caso 1x1 bloccato
assert paths([[1]]) == 0

# Griglia 2x2 senza ostacoli
assert paths([[0, 0], [0, 0]]) == 2  # due cammini: destra->giù, giù->destra

# Griglia 2x2 con un ostacolo
assert paths([[0, 1], [0, 0]]) == 1  # solo giù->destra possibile
assert paths([[0, 0], [1, 0]]) == 1  # solo destra->giù possibile
assert paths([[0, 1], [1, 0]]) == 0  # nessun cammino possibile

# Griglia 3x3 senza ostacoli: cammini = combinazioni binomiali (2+2 choose 2)
assert paths([[0, 0, 0], [0, 0, 0], [0, 0, 0]]) == 6

# Griglia 3x3 con ostacolo centrale
assert paths([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2  # due cammini aggirando il blocco
