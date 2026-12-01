a, b, c = map(int, input().split())
count = 1
while 0 != a * count % b:
    count += 1
for i in range(0, count):
    if i * a % b == c:
        print("YES")
        return
print("NO")
