n = int(input())
for _ in range(n):
    t = int(input())
    r = (t * 3) // 4
    string = "".join("9" for _ in range(r))
    for _ in range(t - r):
        string += "8"
    string += "\n"
    print(string, end="")
