a = input()
b = input()
for i in range(3):
    if b[-(i + 1)] != a[i]:
        print("NO")
        break
else:
    print("YES")
