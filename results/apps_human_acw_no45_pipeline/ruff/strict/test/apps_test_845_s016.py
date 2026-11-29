keyboard = list("qwertyuiopasdfghjkl;zxcvbnm,./")
rorl = (-1, 1)[input() == "R"]
text = input()
ans = "".join(keyboard[keyboard.index(i) - rorl] for i in text)
print(ans)
