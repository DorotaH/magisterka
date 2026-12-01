def main():
    n = int(input())
    arrows, cells = input(), [int(x) for x in input().split()]
    print(solver(arrows, cells))


def solver(arrows, cells):
    for i in range(0, len(arrows)):
        if arrows[i] == "<":
            cells[i] = -cells[i]
    visited, index = [False] * len(cells), 0
    while 1:
        if index >= len(cells) or index < 0:
            return "FINITE"
        elif visited[index] == True:
            return "INFINITE"
        else:
            visited[index] = True
            index += cells[index]


# print(solver(">><", [2, 1, 1]))
# print(solver("><", [1, 2]))
main()
