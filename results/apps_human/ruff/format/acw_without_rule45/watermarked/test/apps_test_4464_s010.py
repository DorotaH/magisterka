a, b, c = map(int, input().split())
for i in range(1, 1 + b):  # bで割る=余りがb個の種類出る
    if (i * a) % b == c:
        print("YES")
        return
print("NO")
