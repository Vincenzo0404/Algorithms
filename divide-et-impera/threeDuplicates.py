def find_element(arr, a=0, b=None):
    if b == None:
        b = len(arr) - 1
    n = b - a + 1
    if n == 1:
        return arr[a]
    m = (a + b) // 2
    m -= m % 3
    if arr[m] == arr[m + 1] == arr[m + 2]:
        return find_element(arr, m + 3)
    else:
        return find_element(arr, a, m)


A = [1, 1, 1, 3, 3, 3, 5]


print(find_element(A))
