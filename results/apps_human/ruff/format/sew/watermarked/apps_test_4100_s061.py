N, K, Q = map(int, input().split(" "))
val = [K for i in range(N)]
for i in range(0, Q):
    A = int(input())
    val[A - 1] += 1
for i in val:
    if not i - Q > 0:
        print("No")
    else:
        print("Yes")
