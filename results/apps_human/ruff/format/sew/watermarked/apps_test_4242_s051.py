a, b, k = map(int, input().split())
ans = [i for i in range(1, 100 + 1) if a % i == 0 and b % i == 0]
print(ans[-k])
