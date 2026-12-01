n, q = list(map(int, input().split()))
a = list(map(int, input().split()))
x = max(a)
y = min(a)
for _ in range(q):
    p = int(input())
    if x >= p and y <= p:
        print("Yes")
    else:
        print("No")
