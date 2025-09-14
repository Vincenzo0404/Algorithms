"""
Dato in input un albero T rappresentato tramite vettore dei padri P[ ] e due vertici
x, y ∈ V (T), progettare un algoritmo che in O(n) restituisca dist(x, y)
"""


def dist_tree(p, x, y):
    d_x = root_dist(p, x)
    d_y = root_dist(p, y)

    max_dist = max(d_x, d_y)
    diff = 0
    while d_x != d_y:
        if max_dist == d_x:
            x = p[x]
            d_x -= 1
        else:
            y = p[y]
            d_y -= 1
        diff += 1
    dist = 0
    while x != y:
        x = p[x]
        y = p[y]
        dist += 1
    return dist * 2 + diff


def root_dist(p, u):
    c = 0
    while p[u] != u:
        c += 1
        u = p[u]
    return c


# Test semplici
def run_tests():
    """
    Test con alberi rappresentati tramite array dei padri.
    Convenzione: p[i] = i significa che i è la radice
    """

    # Test 1: Albero lineare 0-1-2-3
    # Struttura: 0 -> 1 -> 2 -> 3
    print("Test 1: Albero lineare")
    p1 = [0, 0, 1, 2]  # 0 radice, 1 figlio di 0, 2 figlio di 1, 3 figlio di 2
    print(f"dist(0, 3) = {dist_tree(p1, 0, 3)} (atteso: 3)")
    print(f"dist(1, 3) = {dist_tree(p1, 1, 3)} (atteso: 2)")
    print(f"dist(0, 1) = {dist_tree(p1, 0, 1)} (atteso: 1)")
    print(f"dist(2, 2) = {dist_tree(p1, 2, 2)} (atteso: 0)")
    print()

    # Test 2: Albero a Y
    # Struttura:   0
    #             / \
    #            1   2
    #           /
    #          3
    print("Test 2: Albero a Y")
    p2 = [0, 0, 0, 1]  # 0 radice, 1 e 2 figli di 0, 3 figlio di 1
    print(f"dist(1, 2) = {dist_tree(p2, 1, 2)} (atteso: 2)")
    print(f"dist(3, 2) = {dist_tree(p2, 3, 2)} (atteso: 3)")
    print(f"dist(0, 3) = {dist_tree(p2, 0, 3)} (atteso: 2)")
    print()

    # Test 3: Albero più complesso
    # Struttura:     0
    #               / | \
    #              1  2  3
    #             /      |
    #            4       5
    #                   /
    #                  6
    print("Test 3: Albero complesso")
    p3 = [0, 0, 0, 0, 1, 3, 5]  # vari nodi con diversi padri
    print(f"dist(4, 6) = {dist_tree(p3, 4, 6)} (atteso: 5)")
    print(f"dist(1, 3) = {dist_tree(p3, 1, 3)} (atteso: 2)")
    print(f"dist(4, 5) = {dist_tree(p3, 4, 5)} (atteso: 4)")
    print()


if __name__ == "__main__":
    run_tests()
