s = input()

flag = all(s[i + 1] != s[i] for i in range(len(s) - 1))
print(("Good" if flag else "Bad")) 
