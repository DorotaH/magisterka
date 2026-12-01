S = input()
count = 0
list1 = list2 = ""
if S[0] == "A":
    count += 1
if S[2:-1].count("C") == 1:
    count += 1

for n in S:
    if not (n == "A" or n == "C"):
        list2 += n
    else:
        list1 += n
if list2.islower():
    count += 1

if not count == 3:
    print("WA")
else:
    print("AC")
