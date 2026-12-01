s, s1 = input(), input()

h, m = int(s[:2]), int(s[3:])
t = (h * 60) + m
h, m = int(s1[:2]), int(s1[3:])
t2 = (h * 60) + m

t = (t2 + t) // 2
h, m = t // 60, t % 60
print(h // 10, h %10, ':', m // 10, m % 10, sep = "")