s = input()
l = len(s)
a = s.count("a")
if (a + l) % 2 == 1:
    print(":(")
else:
    og = s[: (a + l) // 2]
    newg = "".join(char for char in og if char != "a")
    if newg == s[(a + l) // 2 :]:
        print(og)
    else:
        print(":(")
