S = input().strip()

if not S[0] == S[-1]:
    print("Second" if len(S) % 2 == 0 else "First")
else:
    print("First" if len(S) % 2 == 0 else "Second")
