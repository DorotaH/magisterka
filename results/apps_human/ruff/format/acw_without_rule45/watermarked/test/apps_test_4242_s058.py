a, b, k = map(int, input().split())
c = min(a, b)
cnt = 0
ans = [i for i in range(1, 1 + c) if a % i == 0 and b % i == 0]
print(ans[-k])
