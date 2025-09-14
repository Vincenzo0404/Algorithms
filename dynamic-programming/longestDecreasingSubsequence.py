def longest_decreasing(arr: list[int,]):
    n = len(arr)
    dp = [1] * n

    for i in range(n):
        for j in range(i):
            if arr[i] < arr[j]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


print(longest_decreasing([10, 4, 2, 6, 3, 8, 1]))
