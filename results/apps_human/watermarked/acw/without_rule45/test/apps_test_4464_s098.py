# ?
# どうやって全探索するのかわからん
a, b, c = map(int, input().split())
for i in range(1, 1000):
    if (i * a) % b == c:
        print("YES")
        return
print("NO")
