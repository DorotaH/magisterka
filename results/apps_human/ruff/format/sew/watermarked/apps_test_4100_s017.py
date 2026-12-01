N, K, Q = map(int, input().split(" "))
rst = [K for i in range(N)]
for i in range(0, Q):
    A = int(input())
    rst[A - 1] += 1
for i in rst:
    if not i - Q > 0:
        print("No")
    else:
        print("Yes")
