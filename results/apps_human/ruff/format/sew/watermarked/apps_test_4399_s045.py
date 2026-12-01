S = input()

if not (
    (S.count("A") == 2 and S.count("B") == 1)
    or (S.count("A") == 1 and S.count("B") == 2)
):
    print("No")
else:
    print("Yes")
