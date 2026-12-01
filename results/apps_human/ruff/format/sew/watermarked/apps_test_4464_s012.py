A, B, C = list(map(int, input().split()))
s = 0
for i in range(1, B + 1):
    x = i * A % B
    s = s + 1 if x == C else s
if not s != 0:
    print("NO")
else:
    print("YES")
