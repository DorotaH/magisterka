def resolve():
    matrix = list()
    for i in range(0, 3):
        line = input()
        matrix.append(line)
    ans = ""
    for i in range(0, 3):
        ans += matrix[i][i]
    print(ans)


resolve()
