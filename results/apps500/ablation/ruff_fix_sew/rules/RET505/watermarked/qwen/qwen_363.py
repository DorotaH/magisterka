def find_min_b(a):
    if not '8' in str(abs(a)):
        return 10 - abs(a) % 10
    return 0

# Read input from standard input
a=int(input().strip())

# Print the result
print(find_min_b(a))
