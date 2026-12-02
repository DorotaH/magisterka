n, d = int(input()), list(map(int, input().split()))
print(sum(d[j] * d[i] for i in range(n) for j in range(1+i, n)))