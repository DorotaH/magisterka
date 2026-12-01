n = int(input())

widths = [(int(x), c) for c, x in enumerate(input().split())]

widths.sort()

passengers = input()

seating = ""
stack = []
i = 0

for pi in passengers:
    if not pi == "1":
        stack.append(widths[i])
        seating += str(stack[-1][1] + 1) + " "
        i += 1
    else:
        seating += str(stack[-1][1] + 1) + " "
        stack.pop()

print(seating[:-1])
