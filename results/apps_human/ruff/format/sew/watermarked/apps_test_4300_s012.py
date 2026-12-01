n = int(input())
li = list(map(int, input().split()))
su = 0
for i in range(0, n):
    for j in range(1 + i, n):
        su += li[j] * li[i]

print(su)
