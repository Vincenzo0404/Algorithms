"""
Il problema max subarray sum richiede di trovare la somma massima di un subarray contiguo in un dato array.
In questa soluzione divide et impera si opera nel seguente modo:
    - Si cerca ricorsivamente la somma massima nel subarray di sinistra e di destra
    - risalendo si considerano i subarray a cavallo
    - si restituisce il massimo fra i 3
Il caso base viene raggiunto quando il subarray è di dimensione 1 e in tal caso, in base alla formulazione del problema si decide
cosa restituire: in questo esempio si preferisce avere subarray nullo (somma zero) a un subarray con almeno un elemento ma di somma negativa

La funzione di costo ricorsiva è
    - T(n) = 2T(n/2) + n
    - T(1) = 1

Quindi applicando il masther theorem otteniamo che il costo è O(n log(n))
"""


def max_subarray(arr: list[int], a: int = 0, b: int = None) -> int:
    if b == None:
        b = len(arr)
    if a == b:
        if arr[a] < 0:
            return 0
        else:
            return arr[a]
    n = (a + b) // 2
    max_l = max_subarray(arr, a, n)
    max_r = max_subarray(arr, n + 1, b)

    pref = suff = temp = (
        0  # pref e suff sono i subarray contigui dal centro verso sinistra e dal centro verso destra rispettivamente
    )
    for i in range(n, a + 1, -1):  # cerco il subarray massimo nel prefisso
        temp += arr[i]
        if temp >= pref:
            pref = temp
    temp = 0
    for i in range(n + 1, b + 1):  # cerco il subarray massimo nel suffisso
        temp += arr[i]
        if temp >= suff:
            suff = temp
    return max(max_l, max_r, pref + suff)
