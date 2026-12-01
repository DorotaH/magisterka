a, b, c = map(int, input().split())

n = a
cnt = 1
while b >= cnt:
    if n % b == c:
        print("YES")
        return
    cnt += 1
    n += a
print("NO")
