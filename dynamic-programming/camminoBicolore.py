"""
Sia G un DAG avente vertici colorati di rosso o blu. Dati due vertici x, y ∈ V (G),
progettare un algoritmo che in O(n^3 + mn^2) restituisca True se esiste un cammino
x → y passante per lo stesso numero di vertici blu e rossi (es: un cammino passante
per 8 vertici con 4 rossi e 4 blu), oppure False se tale cammino non esiste.

il costo è O(n^3 + mn^2) perché O(n^3) è per la costruzione di dp, mentre essendo che i possibili stati sono n^2
e per ogni stato faccio lavoro m viene O(mn^2)

"""

from collections import deque

import numpy as np


def bip_path(g: list[tuple[int, list[int]]], x, y):
    BLUE = 1
    RED = 2
    n = len(g)
    # dp[u][b][r] = visitato il nodo i con totale b blu e r rossi nel percorso fino a i
    dp = np.zeros((n, n, n), dtype=bool)
    x_color = g[x][0]
    initial_state = [x, 0, 0]
    initial_state[x_color] += 1
    dp[x][initial_state[1]][initial_state[2]] = True

    q = deque([initial_state])

    while q:
        u, b, r = q.popleft()
        for v in g[u][1]:
            v_color = g[v][0]
            new_state = [v, b, r]
            new_state[v_color] += 1
            new_b, new_r = new_state[1::]
            if not dp[v, new_b, new_r]:
                dp[v, new_b, new_r] = True
                q.append(new_state)

    for k in range(n):
        if dp[y, k, k]:
            return True
    return False


""" questa versione è più efficiente, infatti risulta essere O(n^2) + O(n(n+m)) cioè O(nm) che sarebbe n^2 se il grafo è sparso e n^3 se è denso"""


def bip_path2(g, x, y):
    RED, BLUE = 2, 1
    n = len(g)
    offset = n  # gestisce differenze negative (index error per indici negativi)
    dp = np.zeros((n, 2 * n + 1), dtype=bool)

    # inizializzazione
    start_color = g[x][0]
    dp[x][(1 if start_color == RED else -1) + offset] = True
    q = deque([(x, 1 if start_color == RED else -1)])

    while q:
        u, diff = q.popleft()
        for v in g[u][1]:
            v_color = g[v][0]
            new_diff = diff + (1 if v_color == RED else -1)
            if not dp[v][new_diff + offset]:
                dp[v][new_diff + offset] = True
                q.append((v, new_diff))

    return dp[y][offset]


# 0: rosso, 1: blu
g1 = [
    (2, [1]),  # nodo 0 rosso -> nodo 1
    (1, [2]),  # nodo 1 blu   -> nodo 2
    (2, []),  # nodo 2 rosso
]
# cammino 0 -> 1 -> 2: rossi=2, blu=1 → non bilanciato
assert bip_path(g1, 0, 2) == False

# aggiungiamo un blu finale
g1 = [
    (2, [1]),  # nodo 0 rosso -> nodo 1
    (1, [2]),  # nodo 1 blu   -> nodo 2
    (1, []),  # nodo 2 blu
]
# cammino 0->1->2: rossi=1, blu=2 → non bilanciato
assert bip_path(g1, 0, 2) == False

# cammino bilanciato 0->2 (rossi=1, blu=1)
g2 = [
    (2, [1, 2]),  # nodo 0 rosso -> nodo 1 e 2
    (1, [3]),  # nodo 1 blu -> nodo 3
    (1, [3]),  # nodo 2 blu -> nodo 3
    (2, []),  # nodo 3 rosso
]
# cammino 0->1->3: rossi=2, blu=1 → non bilanciato
# cammino 0->2->3: rossi=2, blu=1 → non bilanciato
assert bip_path(g2, 0, 3) == False

# 0->1->2->3 con rosso, blu, rosso, blu
g3 = [(2, [1]), (1, [2]), (2, [3]), (1, [])]  # 0 rosso  # 1 blu  # 2 rosso  # 3 blu
# cammino 0->1->2->3: rossi=2, blu=2 → bilanciato
assert bip_path(g3, 0, 3) == True

g4 = [(2, [1]), (1, [])]  # nodo 0 rosso  # nodo 1 blu
# cammino 0->0: bilanciato? no, solo 1 rosso
assert bip_path(g4, 0, 0) == False


# 0->1->2->3->4: rosso, blu, rosso, blu, rosso
g6 = [
    (2, [1]),  # 0 rosso
    (1, [2]),  # 1 blu
    (2, [3]),  # 2 rosso
    (1, [4]),  # 3 blu
    (1, []),  # 4 blu
]
# cammino 0->1->2->3: rossi=2, blu=2 → bilanciato
assert bip_path(g6, 0, 3) == True

print("tutti i test superati")
