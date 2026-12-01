n = input()
cnt = sum(bool(n[i] == n[-1 - i])
      for i in range(len(n)))
if cnt == len(n):
    print("Yes")
else:
    print("No")
