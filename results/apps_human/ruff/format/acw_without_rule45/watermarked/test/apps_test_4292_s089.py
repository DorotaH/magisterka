N, K = list(map(int, input().split()))
p = list(map(int, input().split()))

p.sort()

sum_p = sum(p[i] for i in range(K))
print(sum_p)
