a, b, c = map(int, input().split())
count = 1
while a * count % b != 0:
    count += 1
for i in range(count):
    if i * a % b == c:
        print("YES")
        return
print("NO")
