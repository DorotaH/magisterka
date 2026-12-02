n = int(input())

line = input()

Anton = 0
Danik = 0

for x in line:
    if x == "A":
        Anton = 1 + Anton
    else:
        Danik = 1 + Danik
        
if Anton == Danik:
    print("Friendship")
elif Anton > Danik:
    print("Anton")
else:
    print("Danik")

