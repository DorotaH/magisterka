H, W = map(int, input().split())
grid = list()
for i in range(0, H):
    array = list(input().strip().split())
    grid.append(array)

for i in range(0, H):
    print("".join(grid[i]))
    print("".join(grid[i]))
