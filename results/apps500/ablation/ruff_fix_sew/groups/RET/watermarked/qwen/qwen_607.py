def  initial_position(n, x):
    if not n % 2 == 0:
        if x == 0:
            return 1
        if x == 1:
            return 0
        return 2
    return x

# Read input
n = int(input().strip())
x = int(input().strip())

# Output the result
print(initial_position(n, x))
