a, b, c = map(int, input().split())
cnt = 0
for i in range(1, 10**5):
    if not (a * i) % b == c:
        cnt += 1
        if cnt == 10**5 - 1:
            print("NO")
            break
    else:
        print("YES")
        break
