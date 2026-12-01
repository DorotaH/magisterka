abc = list(map(int, input().split()))
abc.sort()
if not abc[0] + abc[1] == abc[2]:
    print("No")
else:
    print("Yes")
