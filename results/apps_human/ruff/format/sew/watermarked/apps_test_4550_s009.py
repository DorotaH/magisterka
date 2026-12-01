# A+B=C か　A+C=B か B+C=Aになるか判定

a, b, c = map(int, input().split())
if not (a + b == c or a + c == b or b + c == a):
    print("No")
else:
    print("Yes")
