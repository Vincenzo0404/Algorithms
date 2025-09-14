"""
(ACQUA NEL VILLAGGIO) – Versione chiara

Abbiamo n case (numerate 1..n).
- Per ogni casa i, costruire un pozzo direttamente collegato a i costa p_i.
- Per ogni coppia di case (i, j) si può costruire una tubatura tra i e j al costo t_{i,j} (si considera non direzionata: collega entrambe).

Obiettivo: trovare il costo minimo per garantire che ogni casa abbia accesso all'acqua, cioè:
- o ha un proprio pozzo,
- oppure è collegata tramite una (o più) tubature a una casa che ha un pozzo.

Formato d’ingresso per la funzione:
- n: int — numero di case (1..n)
- p: list[int] — lista di lunghezza n, dove p[i-1] = p_i
- tubi: list[tuple[int,int,int]] — lista di triple (u, v, c) con 1 ≤ u < v ≤ n e c costo della tubatura tra u e v (non direzionata)

Valore di ritorno:
- int — costo minimo totale.

Nota (teorica, utile per l’implementazione):
Questo è un problema classico modellabile come un **MST con nodo sorgente (pozzo virtuale)**:
si introduce un nodo 0 collegato a ogni casa i con un arco di costo p_i; gli archi tra case sono le tubature (u, v, t_{u,v}).
Il costo minimo richiesto è il costo di un **albero di copertura minimo** su questo grafo esteso.
Nome classico: **Minimum Cost to Supply Water** (variante MST con super-sorgente).
"""

from typing import List, Tuple

from unionFind import *


def costo_minimo_acqua(n: int, p: List[int], tubi: List[Tuple[int, int, int]]) -> int:
    g = [[] for _ in range(n + 1)]
    for i, c in enumerate(p):  # aggiungendo gli archi al nodo sorgente
        tubi.append((i, n, c))
    for u, v, c in tubi:  # crea il  grafo
        g[u].append([v, c])
        g[v].append([u, c])

    dsu = UnionFind(n + 1)
    totalCost = 0
    for u, v, c in sorted(tubi, key=lambda x: x[2]):
        if dsu.find(u) != dsu.find(v):
            totalCost += c
            dsu.unify(u, v)
    return totalCost


# ===========================
# TEST (si eseguono nello stesso file)
# Nota: i test vengono eseguiti solo se la funzione non restituisce None.
# ===========================


def _run_case(n, p, tubi, expected):
    res = costo_minimo_acqua(n, p, tubi)
    if res is None:
        print("⚠️ Implementa 'costo_minimo_acqua'...")
        return False
    assert res == expected, f"Atteso {expected}, ottenuto {res} ..."
    print(f"✅ Test passato per n={n}, p={p}, tubi={tubi}")
    return True


if __name__ == "__main__":
    ran_any = False

    # 1) Caso base: una sola casa, nessuna tubatura
    ran_any |= _run_case(n=1, p=[5], tubi=[], expected=5)

    # 2) Due case: conviene un pozzo + una tubatura economica
    # Pozzi: 5 e 5; tubatura (1,2) costa 1 -> soluzione ottima: pozzo su una casa + tubatura = 6
    ran_any |= _run_case(n=2, p=[5, 5], tubi=[(1, 2, 1)], expected=6)

    # 3) Tre case: un pozzo molto economico e tubi moderati
    # Pozzi: [1, 100, 100]; tubi: (1,2)=2, (2,3)=2, (1,3)=10
    # Soluzione ottima: pozzo a 1 (1) + tubi (1-2)=2 e (2-3)=2 -> totale 5
    ran_any |= _run_case(
        n=3, p=[1, 100, 100], tubi=[(1, 2, 2), (2, 3, 2), (1, 3, 10)], expected=5
    )

    # 4) Tre case: tutti i pozzi uguali e tubi molto costosi -> conviene 3 pozzi
    # Pozzi: [3,3,3], tubi da 10 -> 3 pozzi = 9
    ran_any |= _run_case(
        n=3, p=[3, 3, 3], tubi=[(1, 2, 10), (2, 3, 10), (1, 3, 10)], expected=9
    )

    # 5) Tubi gratuiti che connettono tutte le case -> basta un solo pozzo
    # Pozzi: [5,5,5], tubi: 1-2=0, 2-3=0 -> un pozzo + tubi = 5
    ran_any |= _run_case(n=3, p=[5, 5, 5], tubi=[(1, 2, 0), (2, 3, 0)], expected=5)

    # 6) Tubi duplicati: esiste sia (1,2)=7 che (1,2)=2 -> deve scegliere il più economico
    # Setup: conviene un pozzo economico + tubo economico
    ran_any |= _run_case(
        n=2, p=[1, 100], tubi=[(1, 2, 7), (1, 2, 2)], expected=3
    )  # pozzo a 1 (1) + tubo (1,2)=2

    # 7) Grafi "quasi disconnessi": alcuni nodi meglio con pozzo
    # Pozzi: [5,1,5,5], tubo solo tra (2,3)=2 -> ottimo: pozzi a 1 e 4 (5+5) + pozzo a 2 (1) + tubo 2-3 (2) = 13
    ran_any |= _run_case(n=4, p=[5, 1, 5, 5], tubi=[(2, 3, 2)], expected=13)

    # 8) Caso con costo zero su un pozzo: tutto collegato ai tubi gratuiti o al pozzo zero
    # Pozzi: [0, 10, 10], tubi: (1,2)=1, (2,3)=1 -> pozzo a 1 (0) + tubi 1+1 = 2
    ran_any |= _run_case(n=3, p=[0, 10, 10], tubi=[(1, 2, 1), (2, 3, 1)], expected=2)

    if not ran_any:
        print(
            "🔧 Tests pronti: verranno verificati automaticamente quando implementerai la funzione."
        )
