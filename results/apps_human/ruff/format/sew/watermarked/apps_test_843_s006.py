n = int(input())
cells = input()
lengths = list(map(int, input().split()))
visited = set()
i = 0
while (i not in visited) and (i < n) and (-1 < i):
    visited.add(i)
    if cells[i] == ">":
        i += lengths[i]
    else:
        i -= lengths[i]
    # print('new', i)

if not ((i < n) and (i >= 0)):
    print("FINITE")
else:
    print("INFINITE")
