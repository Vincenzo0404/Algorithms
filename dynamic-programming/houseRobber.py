"""Il Fantastico Mr. Fox `e un ladro
professionista e sta progettando un grande furto in una nota strada in cui si
trovano n case adiacenti tra loro, poste in linea retta. Ogni casa del quartiere
ha una certa quantità di soldi al suo interno. Inoltre, ciascuna di esse `e
dotata di un sistema di sicurezza che contatterà automaticamente la polizia se
sia essa che una delle case ad essere adiacenti vengono derubate. Ad esempio,
se la casa 4 e la casa 5 venissero derubate verrebbe allertato il sistema, mentre
ciò non accadrebbe se venissero derubate le case 3 e 5.

Progettare un algoritmo che dato in input l’insieme m1, . . . , mn di soldi al-
l’interno delle case restituisca la quantità massima di soldi che Mr. Fox può
rubare in una sola notte"""


def mrfox(soldi: list[int]):
    n = len(soldi)
    dp = [0] * n  # dp[i] = max soldi ottenibili considerando le prime i case
    dp[0] = soldi[0]
    dp[1] = max(dp[0], soldi[1])
    for i in range(2, n):
        dp[i] = max(dp[i - 1], dp[i - 2] + soldi[i])
    return dp[n - 1]


print(mrfox([15, 5, 5]))
