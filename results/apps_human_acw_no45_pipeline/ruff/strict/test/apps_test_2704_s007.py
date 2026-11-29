# cook your dish here
n, q = map(int, input().split())
l = list(map(int, input().split()))
mini = min(l)
maxi = max(l)
for _ in range(q):
    m = int(input())
    if maxi >= m and m >= mini:
        print("Yes")
    else:
        print("No")
