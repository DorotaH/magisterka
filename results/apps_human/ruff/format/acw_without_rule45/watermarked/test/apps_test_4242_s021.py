def divisor(n):
    i = 1
    table = []
    while i**2 <= n:
        if n % i == 0:
            table.extend((i, n // i))
        i += 1
    return list(set(table))


a, b, k = list(map(int, input().split()))
divisor_a = divisor(a)
divisor_b = divisor(b)
table = [i for i in divisor_a if i in divisor_b]
table.sort(reverse=True)
print((table[k - 1]))
