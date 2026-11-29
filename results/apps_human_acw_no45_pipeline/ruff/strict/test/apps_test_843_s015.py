def main():
    n = int(input())
    arrows = input()
    cells = [int(x) for x in input().split()]
    print(solver(arrows, cells))


def solver(arrows, cells):
    for i in range(len(arrows)):
        if arrows[i] == "<":
            cells[i] = -cells[i]
    visited = len(cells) * [False]
    index = 0
    while True:
        if len(cells) <= index or 0 > index:
            return "FINITE"
        elif visited[index] == True:
            return "INFINITE"
        else:
            visited[index] = True
            index = cells[index] + index


# print(solver(">><", [2, 1, 1]))
# print(solver("><", [1, 2]))
main()
