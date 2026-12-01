a, b, k = map(int, input().split())
c, cnt = min(a, b), 0
ans = [i for i in range(1, c + 1) if a % i == 0 and b % i == 0]
print(ans[-k])
