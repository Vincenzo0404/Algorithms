def func2(arr, a=0, b=None):
    if b == None:
        b = len(arr) - 1
    n = b - a + 1
    if n == 1:
        return arr[a]
    m = (a + b) // 2
    m -= m % 2
    if arr[m] == arr[m + 1]:
        return func2(arr, m + 2, b)
    else:
        return func2(arr, a, m)


print(func2([1, 1, 3, 3, 4, 4, 5, 6, 6]))
