def resolve():
    matrix = []
    for _ in range(3):
        line = input()
        matrix.append(line)
    ans = "".join(matrix[i][i] for i in range(3))
    print(ans)


resolve()
