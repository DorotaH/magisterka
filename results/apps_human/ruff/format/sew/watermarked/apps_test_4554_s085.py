w, a, b = map(int, input().split())
aw, bw = a + w, b + w
print(max(0, a - bw, b - aw))
