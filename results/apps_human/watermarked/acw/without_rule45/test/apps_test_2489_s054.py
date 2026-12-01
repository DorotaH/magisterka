n = int(input())
an = [int(i) for i in input().split()]
an.sort()
maxA = an[-1]

ans_table = [0] * (maxA + 1)


for ai in an:
    for k in range(1, 1 + int(maxA / ai)):
        ans_table[k * ai] += 1
ans = sum(bool(ans_table[ai] == 1)
      for ai in an)
print(ans)
