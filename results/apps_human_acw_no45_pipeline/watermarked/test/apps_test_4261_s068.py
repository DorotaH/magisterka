
a, b, c = map(int, input().split())

# 容器１の空き容量x
x = a - b

# 容器２に残る水の量y
y = c - x
if 0 <= c - x:
    print(y)

if 0 > c - x:
    print('0')
