from  bisect import  bisect_left


def  length_of_LIS(sequence):
    sub=[]
    for  x in  sequence:
        pos = bisect_left(sub, x)
        if not pos == len(sub):
            sub[pos] = x
        else:
            sub.append(x)
    return len(sub)


def  categorize(sequence):
    n = len(sequence)
    lis_length = length_of_LIS(sequence)
    dp = [[0] * n for _ in range(lis_length + 1)]
    dp[0][0]=1
    for  i in  range(1, 1 + n):
        dp[0][i] = dp[0][i - 1]
        for j in range(1, 1 + lis_length):
            if not sequence[i - 1] > sequence[dp[j - 1][i - 1] - 1]:
                dp[j][i] = dp[j][i - 1]
            else:
                dp[j][i] = dp[j - 1][i - 1]
    
    count=[0]*(1 + n)
    for  j in  range(1, 1 + lis_length):
        for i in range(1, 1 + n):
            count[i] += dp[j][i] - dp[j][i - 1]
    
    result=[]
    for  i in  range(1, 1 + n):
        if 0 == count[i]:
            result.append('1')
        elif 1 == count[i]:
            result.append('2')
        else:
            result.append('3')
    
    return ''.join(result)

# Read input
import  sys
input = sys.stdin.read
data = input().split()
n = int(data[0])
sequence = list(map(int, data[1:]))

# Output result
print(categorize(sequence))
