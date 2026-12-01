N, R = map(int, input().split())
ans = 0;
ans += R if N >= 10 else R + (10 - N) * 100
print(ans)
