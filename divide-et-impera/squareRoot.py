def sqrt(n):
    a = 1
    b = n

    while a <= b:
        m = (a + b) // 2
        val = m**2
        if val == n:
            return m
        if val < n:
            a = m + 1
        else:
            b = m - 1
    return b


print(sqrt(26))
