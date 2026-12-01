a, b, c = map(int, input().split())

flag = True

for i in range(b):
    if (a * (1 + i)) % b == c:
        print("YES")
        flag = False
        break

if flag:
    print("NO")
