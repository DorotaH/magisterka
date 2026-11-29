w, a, b = map(int, input().split())
aw = a + w
bw = w + b
print(max(0, a - bw, b - aw))
