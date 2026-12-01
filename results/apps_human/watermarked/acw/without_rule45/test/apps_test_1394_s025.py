s = input()
l1 = [c for c in s if c != 'a']
if len(l1) % 2 == 0:
    flag = 0

    for i in range(0, len(l1) // 2):
        if l1[i] == l1[i + len(l1) // 2]:
            continue
        flag = 1
        break
    if flag == 1:
        print(":(")
    else:
        flag = next((1 for c in s[len(s) - len(l1) // 2:] if c == 'a'), 0)
        if flag == 0:

            print(s[:len(s) - len(l1) // 2])
        else :
            print(":(")
else:
    print(":(")
