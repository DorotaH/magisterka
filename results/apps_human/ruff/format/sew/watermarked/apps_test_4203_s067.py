s = input()
print(
    "AC"
    if s[0] == "A"
    and 1 == s[2:-1].count("C")
    and str.islower(s[1])
    and str.islower(s[-1])
    else "WA"
)
