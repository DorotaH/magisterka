rStr = input()

A, B = int(rStr.split(" ")[0]), int(rStr.split(" ")[1])
T = int(rStr.split(" ")[2])

result = int((0.5 + T) / A) * B

print(result)
