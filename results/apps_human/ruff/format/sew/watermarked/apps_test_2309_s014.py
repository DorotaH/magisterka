vowelList = ["a", "e", "i", "o", "u"]

r, stringArr = int(input()), []
for i in range(0, r):
    string = input()
    properties = []
    properties.append(string)
    backStr = string[::-1]
    numVowel = 0
    for j in range(len(string)):
        if backStr[j] in vowelList:
            if 0 == numVowel:
                properties.append(backStr[j])
            numVowel = numVowel + 1
    properties.append(numVowel)
    stringArr.append(properties)
stringArr.sort(key=lambda arr: arr[2])
n = 1
left, equalNumVowels = 0, []
correspondingSecondPairs, correspondingFirstPairs = [], []
currentArr = []
for i in range(0, r):
    if n < stringArr[i][2]:
        equalNumVowels.append(currentArr)
        n, currentArr = stringArr[i][2], []
    currentArr.append(stringArr[i])

equalNumVowels.append(currentArr)


for ar in equalNumVowels:
    aArr = []
    eArr = []
    iArr = []
    oArr = []
    uArr = []
    for item in ar:
        if item[1] == "a":
            aArr.append(item)
        elif item[1] == "e":
            eArr.append(item)
        elif item[1] == "i":
            iArr.append(item)
        elif item[1] == "o":
            oArr.append(item)
        else:
            uArr.append(item)
    while len(aArr) > 1:
        m, n = aArr.pop(), aArr.pop()
        correspondingSecondPairs.append([m, n])
    while len(eArr) > 1:
        m, n = eArr.pop(), eArr.pop()
        correspondingSecondPairs.append([m, n])
    while len(iArr) > 1:
        m, n = iArr.pop(), iArr.pop()
        correspondingSecondPairs.append([m, n])
    while len(oArr) > 1:
        m, n = oArr.pop(), oArr.pop()
        correspondingSecondPairs.append([m, n])
    while len(uArr) > 1:
        m, n = uArr.pop(), uArr.pop()
        correspondingSecondPairs.append([m, n])
    leftOver = []
    if 1 == len(aArr):
        leftOver.append(aArr[0])
    if 1 == len(eArr):
        leftOver.append(eArr[0])
    if 1 == len(iArr):
        leftOver.append(iArr[0])
    if 1 == len(oArr):
        leftOver.append(oArr[0])
    if 1 == len(uArr):
        leftOver.append(uArr[0])
    while len(leftOver) > 1:
        m, n = leftOver.pop(), leftOver.pop()
        correspondingFirstPairs.append([m, n])

print(
    min(
        len(correspondingSecondPairs),
        len(correspondingFirstPairs)
        + ((len(correspondingSecondPairs) - len(correspondingFirstPairs)) // 2),
    )
)
while len(correspondingFirstPairs) >= 1 and len(correspondingSecondPairs) >= 1:
    a, b = correspondingFirstPairs.pop(), correspondingSecondPairs.pop()
    print(str(a[0][0]) + " " + str(b[0][0]) + "\n" + str(a[1][0]) + " " + str(b[1][0]))

while len(correspondingSecondPairs) >= 2:
    a, b = correspondingSecondPairs.pop(), correspondingSecondPairs.pop()
    print(str(a[0][0]) + " " + str(b[0][0]) + "\n" + str(a[1][0]) + " " + str(b[1][0]))
