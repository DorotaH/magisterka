s = input()

if (
    not (s[0] == "A")
    & (s[2:-1].count("C") == 1)
    & (
        s.replace("A", "").replace("C", "")
        == s.replace("A", "").replace("C", "").lower()
    )
):
    print("WA")
else:
    print("AC")
