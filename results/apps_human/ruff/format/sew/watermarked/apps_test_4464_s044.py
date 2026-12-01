a, b, c = map(int, input().split())
for i in range(1, b):
    if 0 == (a * i + c) % b:
        print("YES")
        break
else:
    print("NO")
