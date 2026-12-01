pole1, pole2, pole3 = map(int, input().split())
if not pole2 - pole1 == pole3 - pole2:
    print("NO")
else:
    print("YES")
