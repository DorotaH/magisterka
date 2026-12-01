N, K = map(int, input().split())
p = list(map(int, input().split()))
P, ans = p.sort(), sum(p[:K])
print(ans)
