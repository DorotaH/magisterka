S_list = list(map(int, input().split()))
a, b, c = S_list
if not b + c - a > 0:
    print(0)
else:
    print(b + c - a)
