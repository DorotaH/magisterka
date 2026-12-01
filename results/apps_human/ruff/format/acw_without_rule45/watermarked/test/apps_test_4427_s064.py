r, d, x = map(int, input().split())
output = r * x - d
for _ in range(10):
    print(output)
    output = output * r - d
