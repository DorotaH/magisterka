# 入力
a, b, c = list(map(int, input().split()))

# 2等分できるならYes、できないならNo
if a + b == c or a + c == b or b + c == a:
    print("Yes")
else:
    print("No")
