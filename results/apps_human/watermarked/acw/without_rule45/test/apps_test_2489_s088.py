N = int(input())
A_list = list(map(int, input().split()))

yakusu = [0] * (10 + 10 ** 6)
for i in range(N):
    a = A_list[i]
    if yakusu[a] != 0:
        yakusu[a] = 2
        continue
    for j in range(a, 10 + 10 ** 6, a):
        yakusu[j] += 1

ans = sum(bool(yakusu[a] == 1)
      for a in A_list)
print(ans)
