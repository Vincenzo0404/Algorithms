"""Giocando con vostra figlia Irene tro-
vate n scatole rettangolari, ciascuna descritta da una tripla di dimensioni
(wi, di, hi), ossia larghezza, profondit`a e altezza. Irene vuole costruire una
torre stabile impilando le n scatole a disposizione.
Affinch´e una scatola i possa essere messa al di sopra di un’altra scatola j, `e
necessario che le dimensioni della base della scatola i siano minori o uguali
a quelle della base della scatola j su cui poggia. Ad esempio, una scatola con
base 4 × 3 non pu`o essere poggiata su una scatola con base 2 × 3, ma pu`o
essere poggiata su una scatola con base 4 × 4.
1. Assumendo che le scatole non possano essere ruotate, ossia che per ogni
scatola solo la dimensione hi possa essere rivolta verso l’alto mentre wi
e di ne definiscono la base, progettare un algoritmo di costo O(n3) che
date in input le dimensioni delle scatole restituisca l’altezza massima
ottenibile per la torre
2. Tramite la soluzione del punto precedente, progettare un algoritmo di
tempo O(n3) che ricavi l’ordine delle scatole che compongono la torre"""


def max_tower(boxes):
    n = len(boxes)
    # boxes[i] = (w, d, h)
    # Ordina per larghezza decrescente, poi profondità decrescente
    boxes.sort(key=lambda x: (-x[0], -x[1]))

    dp = [0] * n  # altezza max torre con i in cima
    parent = [-1] * n  # per ricostruire la torre

    for i in range(n):
        dp[i] = boxes[i][2]  # almeno la scatola stessa
        for j in range(i):
            if boxes[i][0] <= boxes[j][0] and boxes[i][1] <= boxes[j][1]:
                if dp[j] + boxes[i][2] > dp[i]:
                    dp[i] = dp[j] + boxes[i][2]
                    parent[i] = j

    # altezza massima (indice)
    best = max(range(n), key=lambda i: dp[i])

    # ricostruzione torre
    tower = []
    while best != -1:
        tower.append(boxes[best])
        best = parent[best]
    tower.reverse()

    return dp[max(range(n), key=lambda i: dp[i])], tower


# Esempio
boxes = [(4, 4, 5), (3, 3, 4), (2, 2, 6), (1, 5, 3)]
h, order = max_tower(boxes)
print("Altezza massima:", h)
print("Torre:", order)
