n, q = list(map(int, input().split()))
a1 = list(map(int, input().split()))
b = min(a1)
c = max(a1)
for _ in range(q):
    s = int(input())
    if b <= s and c >= s:
        print("Yes")
    else:
        print("No")
