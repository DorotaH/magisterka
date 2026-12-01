X, Y, Z = [int(i) for i in input().split()]

n, m = X // (Y + Z), X % (Y + Z)

if not m >= Z:
    print((n - 1))
else:
    print(n)
