T = int(input())
for _ in range(T):
    n = int(input())
    if n <= 3:
        print(-1)
    else:
        left = list(range(1, 1 + n, 2))
        right = [4, 2]
        for i in range(6, 1 + n, 2):
            right.append(i)
        right.reverse()

        for i in left:
            right.append(i)

        for i in right:
            print(i, end=" ")
        print("")
