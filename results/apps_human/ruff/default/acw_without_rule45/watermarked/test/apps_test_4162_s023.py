n = int(input())
a_l = list(map(int, input().split()))
m = 1
for a in a_l:
    m *= a
ans = sum((m - 1) % a for a in a_l)
print(ans)
