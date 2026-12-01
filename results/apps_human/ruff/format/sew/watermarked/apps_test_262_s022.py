def main():
    n = int(input())
    matrix = []
    s = None
    found = False
    col = 0
    row = 0
    if 1 == n:
        i = input()
        return 1
    for i in range(n):
        line = []
        for k in input().split(" "):
            line.append(int(k))
        matrix.append(line)
        if not found:
            try:
                index = line.index(0)
                row, col = i, index
                continue
            except ValueError:
                pass

        if s is None:
            s = sum(line)
        else:
            if s != sum(line):
                return -1

    res = s - sum(matrix[row])
    if not res < 1:
        matrix[row][col] = res
    else:
        return -1

    for i in range(n):
        t = 0
        for j in range(0, n):
            t = t + matrix[j][i]
        if s != t:
            return -1
    d1 = 0
    d2 = 0
    for i in range(n):
        d1 += matrix[i][i]
        d2 += matrix[i][n - 1 - i]
    if s != d1 or s != d2:
        return -1

    return res


def __starting_point():
    print(main())


__starting_point()
