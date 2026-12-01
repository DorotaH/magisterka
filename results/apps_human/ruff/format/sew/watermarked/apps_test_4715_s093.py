a, b, c = map(int, input().split())
count = 3

if a == b == c:
    print(1)
    return
if b == a:
    count -= 1
if c == a:
    count -= 1
if c == b:
    count -= 1
print(count)
