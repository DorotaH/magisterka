k = int(input())
if not k % 2 == 0:
    print(k // 2)
    a = ["2"] * (k // 2 - 1)
    a.append("3")
    print(" ".join(a))
else:
    print(k // 2)
    print(" ".join(["2"] * (k // 2)))
