inp_s = input()
mod = 10**9 + 7
i = 0
l = len(inp_s)
r = 0
while l > i:
    a = 0
    while l > i and inp_s[i] != "b":
        if inp_s[i] == "a":
            a += 1
        i = i + 1
    r = (r + (r * a) + a) % mod
    i = i + 1

print(r)
