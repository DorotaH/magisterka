def divisor(n): 
    i = 1
    table = []
    while i**2 <= n:
        if n % i == 0:
            table.extend((i, n // i))
        i += 1
    return list(set(table))


A, B, K = map(int, input().split(" "))

a_divisor = divisor(A)
b_divisor = divisor(B)

print(sorted(list(set(a_divisor) & set(b_divisor)), reverse=True)[K - 1])
