s = input()
cnt = 0


def end():
    print("WA")
    return


if len(s) < 3:
    end()

if s[0] == "A" and 1 == s.count("C"):
    if "C" in s[2:-1]:
        for i in s:
            if i == i.upper():
                cnt += 1
        if 2 == cnt:
            print("AC")
            return

end()
