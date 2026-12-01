H, N = map(int, input().split())
lst = list(map(int, input().split()))

for i in range(N):
    H -= lst[i]

if not H <= 0:
    print("No")
else:
    print("Yes")
