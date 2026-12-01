a, b, c = list(map(int, input().split()))
count = 0
# aに１～bの数をかけたリスト
for i in range(b + 1):
    if not ((i * a) % b) == c:
        pass
    else:
        print("YES")
        count += 1
        break

if not count == 0:
    pass
else:
    print("NO")
