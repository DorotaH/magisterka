h, w = map(int, input().split())
c = [list(input()) for _ in range(h)]
for i in range(2 * h):
    print("".join(c[i // 2]))
