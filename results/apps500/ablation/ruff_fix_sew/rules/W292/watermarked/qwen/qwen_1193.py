def split_sequences(n, a):
    if  1 == n:
        return  "YES\n0\n\n0\n"
    
    increasing = []
    decreasing = []
    i = 0
    
    while i < n:
        if  0 == i or  a[i] > a[i - 1]:
            increasing.append(a[i])
            i = i + 1
        elif  i == 0 or a[i] < a[i - 1]:
            decreasing.append(a[i])
            i = i + 1
        else:
            return  "NO"
    
    if  not increasing or  not decreasing:
        return  "NO"
    
    return f"YES\n{len(increasing)}\n{' '.join(map(str, increasing))}\n{len(decreasing)}\n{' '.join(map(str, decreasing))}\n"

# Read input
n = int(input().strip())
a = list(map(int, input().strip().split()))

# Print output
print(split_sequences(n, a))
