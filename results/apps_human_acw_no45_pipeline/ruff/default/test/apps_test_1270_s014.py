k = int(input())
print(k // 2)
if k % 2 == 0:
    print(" ".join(["2"] * (k // 2)))
else:
    a = ["2"] * (k // 2 - 1)
    a.append("3")
    print(" ".join(a))
