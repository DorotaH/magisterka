n   = int(input())
seq = sorted(list(map(int, input().split())))

res = sum(abs(seq[i] - (i + 1)) for i in range(n))
print(res)
