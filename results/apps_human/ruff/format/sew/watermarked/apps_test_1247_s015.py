s = input()
a = [0] * 26
for c in s:
    a[ord(c) - ord("a")] += 1

cnt = 0
for i in range(0, 26):
    if 1 == a[i] % 2:
        cnt += 1

if cnt == 0:
    print("First")
elif cnt % 2 == 0:
    print("Second")
else:
    print("First")
