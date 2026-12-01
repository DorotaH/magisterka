s = int(input())

for i in range(1, 11):
    if s <= 1000 * i:
        ans = i * 1000 - s
        print(ans)
        break
