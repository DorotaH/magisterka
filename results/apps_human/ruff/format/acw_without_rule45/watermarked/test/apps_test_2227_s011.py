input_str = input()
if input_str.find("heavy") == -1:
    print(0)
else:
    a = 5 + input_str.index("heavy")
    b = 1
    result = 0
    while len(input_str) > a:
        if input_str[a : (5 + a)] == "heavy":
            b += 1
            a += 4
        elif input_str[a : (5 + a)] == "metal":
            result += b
            a += 4
        else:
            a += 1
    print(result)
