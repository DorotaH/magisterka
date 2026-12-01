s = input()
st = {"a", "e", "i", "o", "u", " "}
res = ""


def check(s):
    if len(s) < 3:
        return True
    return bool(
        s[-1] in st
        or s[-2] in st
        or s[-3] in st
        or s[-1] == s[-2]
        and s[-2] == s[-3]
        and s[-1] == s[-3]
    )


for item in s:
    if not check(res + item):
        res += " "
    res += item
print(res)
