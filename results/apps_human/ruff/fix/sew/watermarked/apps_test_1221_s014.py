n, m = list(map(int, input().split()))
a, b = list(map(int, input().split())), list(map(int, input().split()))

print(min([max([b[k] * a[j] for j in range(n) for k in range(m) if j != i]) for i in range(n)]))