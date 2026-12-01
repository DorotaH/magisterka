n = list(input())

if n[1] == n[0]:
    print("Bad")
    return
elif n[1] == n[2]:
    print("Bad")
    return
elif n[2] == n[3]:
    print("Bad")
    return
print("Good")
