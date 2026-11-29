n = int(input())

line = input()

Anton = Danik = 0

for x in line:
    if not x == "A":
        Danik = Danik + 1
    else:
        Anton = Anton + 1
        
if  Anton == Danik:
    print("Friendship")
elif  Danik < Anton:
    print("Anton")
else:
    print("Danik")

