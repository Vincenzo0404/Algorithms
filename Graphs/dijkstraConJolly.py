"""
(CAMMINO MINIMO CON JOLLY)

Dato un grafo diretto G con pesi positivi sugli archi e due vertici u e v, trovare il cammino di costo minimo
da u a v considerando che si può usare un “Jolly” una sola volta per azzerare il peso di un arco.

Formato d’ingresso per la funzione:
- n: int — numero di vertici (1..n)
- edges: list[tuple[int, int, int]] — lista di archi (u, v, w) con peso w>0
- start: int — vertice di partenza
- end: int — vertice di arrivo

Valore di ritorno:
- list[int] — vertici del cammino minimo da start a end usando al massimo un Jolly, ordinati dalla partenza all’arrivo

Nome classico: Variante del Single-Source Shortest Path con un arco scontato (a volte chiamato “Discount Edge SSSP”)
"""

import heapq
from typing import List, Tuple


def shortest_path_with_jolly(
    n: int, g: List[List[Tuple[int, int]]], start: int, end: int
) -> List[int]:
    heap: list[tuple[int, int, int]] = []
    dist = [[float("inf") for _ in range(n)] for _ in range(2)]
    parent = [[-1 for _ in range(n)] for _ in range(2)]

    heapq.heappush(heap, (0, start, 0))
    parent[0][start] = parent[1][start] = start
    dist[0][start] = 0

    while heap:
        d_u, u, jolly = heapq.heappop(heap)
        if dist[jolly][u] < d_u:
            continue
        for edge in g[u]:
            v, w = edge
            if not jolly and dist[1][v] > d_u:  # uso il jolly
                heapq.heappush(heap, (d_u, v, 1))
                dist[1][v] = d_u
                parent[1][v] = u
            if dist[0][v] > d_u + w:
                heapq.heappush(heap, (d_u + w, v, 0))  # non uso il jolly
                dist[0][v] = d_u + w
                parent[0][v] = u

    path = []
    # Ricostruisci il path finale scegliendo il percorso migliore tra con e senza jolly
    if dist[1][end] < dist[0][end]:
        jolly_used = 1
    else:
        jolly_used = 0

    cur = end
    while True:
        path.append(cur)
        if parent[jolly_used][cur] == cur:
            break
        cur = parent[jolly_used][cur]
    path.reverse()
    return path


def _run_case(n, g, start, end, expected):
    res = shortest_path_with_jolly(n, g, start, end)
    if res is None:
        print(
            "⚠️ Implementa 'shortest_path_with_jolly' per far partire i test di correttezza."
        )
        return False
    assert (
        res == expected
    ), f"Atteso {expected}, ottenuto {res} per input n={n}, start={start}, end={end}"
    return True


if __name__ == "__main__":
    ran_any = False

    # 1) Tre nodi: usa jolly su arco 1->2
    # 1->2=4, 2->3=5, 1->3=10
    g1 = [[(1, 4), (2, 10)], [(2, 5)], []]  # 0  # 1  # 2
    ran_any |= _run_case(3, g1, 0, 2, [0, 1, 2])

    # 2) Quattro nodi: usa jolly su arco 0->2
    # 0->1=2, 1->3=5, 0->2=4, 2->3=1
    g2 = [[(1, 2), (2, 4)], [(3, 5)], [(3, 1)], []]  # 0  # 1  # 2  # 3
    ran_any |= _run_case(4, g2, 0, 3, [0, 2, 3])

    # 3) Due nodi: usa jolly sull’unico arco
    g3 = [[(1, 7)], []]  # 0  # 1
    ran_any |= _run_case(2, g3, 0, 1, [0, 1])

    # 4) Tre nodi: usa jolly su arco 1->2
    g4 = [[(1, 3)], [(2, 4)], []]  # 0  # 1  # 2
    ran_any |= _run_case(3, g4, 0, 2, [0, 1, 2])

    # 5) Tre nodi: usa jolly su arco diretto 0->2
    g5 = [[(1, 1), (2, 3)], [(2, 1)], []]  # 0  # 1  # 2
    ran_any |= _run_case(3, g5, 0, 2, [0, 2])

    if not ran_any:
        print(
            "🔧 Tests pronti: verranno verificati automaticamente quando implementerai la funzione."
        )
