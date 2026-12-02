n = int(input())
for i in range(n):
    l = sorted(list(map(int, input().split(' '))))
    if not l[2] > l[0] + l[1] + 1:
        print("Yes")
    else:
        print("No")
    