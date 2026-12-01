s, answer = input(), "WA"
if s[0] == "A":
    if 1 == s.count("C", 2, len(s) - 1):
        a = s.index("C")
        t = s[1:a] + s[1 + a :]
        if t.islower():
            answer = "AC"

print(answer)
