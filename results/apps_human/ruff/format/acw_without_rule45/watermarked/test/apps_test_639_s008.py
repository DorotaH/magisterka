n, x = map(int, input().split())

A = set(map(int, input().split()))

cnt = sum(i not in A for i in range(x)) + (x in A)
print(cnt)
