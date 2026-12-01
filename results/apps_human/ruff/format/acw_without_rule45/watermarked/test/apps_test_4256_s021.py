# 入力:N,M(int:整数)
def input2():
    return map(int, input().split())


a, b, c = input2()
if c <= b // a:
    print(c)
else:
    print(b // a)
