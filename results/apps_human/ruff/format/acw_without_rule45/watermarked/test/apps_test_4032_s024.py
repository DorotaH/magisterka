n, k = list(map(int, input().split()))
lst = list(map(int, input().split()))
cnt = 0

while n and k >= lst[0]:
    lst.pop(0)
    n -= 1
    cnt += 1

while n and k >= lst[n - 1]:
    lst.pop(n - 1)
    n -= 1
    cnt += 1

print(cnt)
