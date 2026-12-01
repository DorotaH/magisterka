n, a, x, b, y = list(map(int, input().split()))
join = False
# print(min((x-a)%n, (b-y)%n))
for _ in range(1 + min((x - a) % n, (b - y) % n)):
    if a == b:
        join = True
    a += 1
    a %= n
    b -= 1
    b %= n
if join:
    print("YES")
else:
    print("NO")
