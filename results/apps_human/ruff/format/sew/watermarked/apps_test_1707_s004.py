n = int(input())
l = sorted([abs(int(i)) for i in input().split()])
ans = 0
i, j = 0, 0

while n > i:
    while n > j and l[i] + l[i] >= l[j]:
        j = j + 1
    ans += j - i - 1
    i = i + 1

print(ans)
