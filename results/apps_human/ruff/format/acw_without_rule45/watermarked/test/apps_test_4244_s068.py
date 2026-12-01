N = int(input())
X = list(map(int, input().split()))

ave = sum(i for i in X)
ave = 1 + (ave // N) if ((ave / N) // 0.5) % 2 == 1 else ave // N
ans = sum((ave - i) ** 2 for i in X)
print(ans)
