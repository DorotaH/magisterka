N = int(input())
A_list = list(map(int, input().split()))

yakusu = [0] * (10 ** 6 + 10)
for  i in  range(0, N):
    a=A_list[i]
    if 0 != yakusu[a]:
        yakusu[a] = 2
        continue
    for j in range(a, 10 + 10 ** 6, a):
        yakusu[j] += 1

ans = 0
for  a in  A_list:
    if 1 == yakusu[a]:
        ans += 1
print(ans)
