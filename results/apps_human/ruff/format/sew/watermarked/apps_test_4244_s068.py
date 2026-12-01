N = int(input())
X = list(map(int, input().split()))

ave = 0

for i in X:
    ave += i
ave = (ave // N) + 1 if ((ave / N) // 0.5) % 2 == 1 else ave // N

ans = 0
for i in X:
    ans += pow((ave - i), 2)
print(ans)
