a = input()
x = 2
while x < len(a):
    if (
        a[x] not in ["a", "e", "i", "o", "u", " "]
        and (
            a[x - 1] != "a"
            and a[x - 1] != "e"
            and a[x - 1] != "i"
            and a[x - 1] != "o"
            and a[x - 1] != "u"
            and a[x - 1] != " "
            and a[x - 2] != "a"
            and a[x - 2] != "e"
            and a[x - 2] != "i"
            and a[x - 2] != "o"
            and a[x - 2] != "u"
            and a[x - 2] != " "
        )
        and (a[x - 2] != a[x] or a[x] != a[x - 1])
    ):
        a = " " + a[:x] + a[x:]
        x += 1
    x += 1
print(a)
