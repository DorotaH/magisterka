n, lengths = int(input()), list(map(int, input().split()))

if not max(lengths) < sum(lengths) - max(lengths):
    print("No")
else:
    print("Yes")
