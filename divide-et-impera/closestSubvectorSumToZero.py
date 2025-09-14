def closest_subvector(arr: list[int]):
    n = len(arr)
    # 1️⃣ Calcolo prefissi cumulativi
    prefix_sum = [0] * (n + 1)
    for i in range(n):
        prefix_sum[i + 1] = prefix_sum[i] + arr[i]

    # 2️⃣ Accoppia ogni prefisso con il suo indice e ordina per somma
    prefix_sorted = [(s, idx) for idx, s in enumerate(prefix_sum)]
    prefix_sorted.sort(key=lambda x: x[0])

    # 3️⃣ Cerca la coppia di prefissi consecutivi con differenza minima
    closest = float("inf")
    start = end = 0
    for i in range(1, n + 1):
        s1, idx1 = prefix_sorted[i - 1]
        s2, idx2 = prefix_sorted[i]
        diff = abs(s2 - s1)
        if diff < closest:
            closest = diff
            start, end = min(idx1, idx2), max(idx1, idx2)

    # 4️⃣ La somma del subarray è prefix_sum[end] - prefix_sum[start]
    return arr[start:end], closest
