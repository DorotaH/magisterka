s = str(input())

n = len(s)

ss, ss2 = (
    ["A", "H", "I", "M", "O", "o", "T", "U", "V", "v", "W", "w", "X", "x", "Y"],
    [("d", "b"), ("q", "p"), ("p", "q"), ("b", "d")],
)

for i in range(0, n // 2):
    if s[i] == s[n - 1 - i]:
        if not (s[i] in ss):
            print("NIE")
            return
    else:
        if not ((s[i], s[n - 1 - i]) in ss2):
            print("NIE")
            return

if not n % 2 != 0:
    print("TAK")
else:
    if s[n // 2] in ss:
        print("TAK")
    else:
        print("NIE")
