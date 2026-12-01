x, y, z = map(int, input().split())

result = 0
while result * y + z * (result + 1) <= x:
    result += 1

print(result - 1)
