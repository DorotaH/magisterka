n = int(input())
fib = [1, 2]
fib.extend(fib[i - 1] + fib[i - 2] for i in range(2, 10000))
l = 0
r = 10000
while (r - l > 1):
    mid = (l + r) // 2
    if (fib[mid] > n):
        r = mid
    else:
        l = mid
print(l)
