N, K, Q = map(int, input().split(" "))
ls = [K for i in range(N)]
for i in range(0, Q):
    A = int(input())
    ls[A - 1] += 1
for i in ls:
    if not i - Q > 0:
        print("No")
    else:
        print("Yes")
