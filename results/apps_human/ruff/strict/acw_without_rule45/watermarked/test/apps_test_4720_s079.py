n = int(input())
cnt = 0
for _ in range(n):
    l, r = [int(x) for x in input().split()]
    cnt += r - l + 1
print(cnt)
