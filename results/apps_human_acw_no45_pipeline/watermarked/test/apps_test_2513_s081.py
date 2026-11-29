n = int(input())
s = input()
s += s[1] + s[0]
case = ["SS", "SW", "WS", "WW"]
for x in case:
    animal = x
    for i in range(1, 1 + n):
        if (s[i] == "o" and animal[i] == "S") or (s[i] == "x" and animal[i] == "W"):
            animal += "S" if animal[i - 1] == "S" else "W"
        elif animal[i - 1] == "S": 
                animal += "W"
        else: 
            animal += "S"
    if animal[-2:] == x:
        print(animal[:n])
        return
print(-1)
