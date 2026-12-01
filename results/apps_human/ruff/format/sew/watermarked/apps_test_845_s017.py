ch, st = input(), input()
d0, st2 = {"R": -1, "L": 1}, "qwertyuiopasdfghjkl;zxcvbnm,./"
print("".join([st2[st2.find(ch2) + d0[ch]] for ch2 in st]))
