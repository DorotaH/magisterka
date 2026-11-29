h, w = map(int, input().split())
c = []
for _ in range(h):
    s = input()
    c.extend((s, s))
print("\n".join(c))
