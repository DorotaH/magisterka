q = int(input())
for _ in range(q):
    l = list(map(int, input().split()))
    l.sort()
    if l[2] <= l[1] + l[0] + 1:
        print("Yes")
    else:
        print("No")
