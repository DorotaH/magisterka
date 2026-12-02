def main():
    n, d, k = list(map(int, input().split()))
    if n == 2 and d == 1 and k == 1:
        print("YES")
        print("1 2")
        return 0
    if n == 1 + d and k - 1:
        print("YES")
        for i in range(1, 1 + d):
            print(i, i + 1)
        return 0
    if n < 1 + d or k <= 2 or d == 1:
        print("NO")
        return 0
    if d % 2 == 0:
        if (k - 2) * n > -2 + k * (k - 1) ** (d // 2):
            print("NO")
            return 0
        print("YES")
        for i in range(1, 1 + d):
            print(i, i + 1)
        nodes = 1 + d
        leaves = [1 + d // 2]
        dev = 0
        while True:
            new_leaves = []
            for i in leaves:
                for _ in range(k - 1 - (i <= 1 + d)):
                    nodes += 1
                    print(i, nodes)
                    new_leaves.append(nodes)
                    if nodes == n:
                        return 0
            dev += 1
            leaves = new_leaves + [1 - dev + d // 2, dev + 1 + d // 2]

    else:
        if (k - 2) * n > -2 + k * (k - 1) ** (d // 2) + (k - 2) * (k - 1) ** (d // 2):
            print("NO")
            return 0
        print("YES")
        for i in range(1, 1 + d):
            print(i, i + 1)
        nodes = 1 + d
        leaves = [1 + d // 2, 2 + d // 2]
        dev = 0
        while True:
            new_leaves = []
            for i in leaves:
                for _ in range(k - 1 - (i <= 1 + d)):
                    nodes += 1
                    print(i, nodes)
                    new_leaves.append(nodes)
                    if nodes == n:
                        return 0
            dev += 1
            leaves = new_leaves + [1 - dev + d // 2, dev + 2 + d // 2]


main()
