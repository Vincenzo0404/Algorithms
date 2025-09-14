"""Dato due array ordinati nums1 e nums2 (possono avere lunghezze diverse e anche essere vuoti),

trova la mediana dell'insieme ottenuto unendo tutti gli elementi di nums1 e nums2.

Definizione di mediana:

Se il numero totale di elementi è dispari, la mediana è l'elemento centrale.

Se è pari, la mediana è la media aritmetica dei due elementi centrali.

Restituisci la mediana come valore numerico (può essere reale).

Vincoli/assunzioni

nums1 e nums2 sono ordinati in ordine non decrescente.

Gli elementi sono numeri (tipicamente interi).

Possono contenere ripetizioni.

Le lunghezze m e n possono essere zero o maggiori."""

from math import inf


def findMedianSortedArrays(nums1: list[int], nums2: list[int]) -> float:
    # assicuriamoci che nums1 sia il più corto
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1

    n1, n2 = len(nums1), len(nums2)
    total = n1 + n2
    half = total // 2

    # l, r rappresentano il minimo e il massimo numero di elementi da mettere rispettivamente a sinistra e a destra
    l, r = 0, n1
    while True:
        cut1 = (l + r) // 2  # quante celle prendo da nums1
        cut2 = (
            half - cut1
        )  # quante celle prendo da nums2 (la sinistra totale deve sempre contenere esattamente half elementi)

        # valori intorno ai tagli
        left1 = nums1[cut1 - 1] if cut1 > 0 else -inf
        right1 = nums1[cut1] if cut1 < n1 else inf
        left2 = nums2[cut2 - 1] if cut2 > 0 else -inf
        right2 = nums2[cut2] if cut2 < n2 else inf

        # se il massimo a sinistra è <= del minimo a destra ho trovato la mediana
        if left1 <= right2 and left2 <= right1:
            if total % 2:  # dispari → la mediana è il max della sinistra
                return max(left1, left2)
            else:  # pari → media tra max sinistra e min destra
                return (max(left1, left2) + min(right1, right2)) / 2

        # se ho preso troppi da nums1 → sposto a sinistra
        elif left1 > right2:
            # al massimo ne prendo cut1-1 (se left1 > right2 vuol dire che ne avevo presi troppi quindi so già che cut1 è troppo perciò -1)
            r = cut1 - 1
        # se ho preso troppo pochi da nums1 → sposto a destra
        else:
            l = cut1 + 1


def median(a):
    return
