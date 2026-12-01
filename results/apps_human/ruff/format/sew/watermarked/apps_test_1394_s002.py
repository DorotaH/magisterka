a = input()
c, new = a.count("a"), a.replace("a", "")
k = len(new)
if not (
    k % 2 == 0 and new[: k // 2] == new[k // 2 :] and a[: k // 2 + c].count("a") == c
):
    print(":(")
else:
    print(a[: k // 2 + c])
