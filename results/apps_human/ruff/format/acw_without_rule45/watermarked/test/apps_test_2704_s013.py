# cook your dish here
n, q = list(map(int, input().split()))
l = list(map(int, input().split()))
mi = min(l)
mx = max(l)
for _ in range(q):
    m = int(input())
    if mx >= m and mi <= m:
        print("Yes")
    else:
        print("No")
