h, w = list(map(int, input().split()))
c = [list(input()) for _ in range(h)]
cc = [[] for _ in range(2 * h)]
for i in range(h):
    cc[i * 2].append(c[i])
    print(("".join(*cc[i * 2])))
    cc[i * 2 + 1].append(c[i])
    print(("".join(*cc[i * 2 + 1])))

