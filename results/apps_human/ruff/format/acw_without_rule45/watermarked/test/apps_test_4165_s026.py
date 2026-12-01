N = int(input())
widths = list(map(int, input().split()))

Notmax_widths = sum(widths) - max(widths)
result = "Yes" if max(widths) < Notmax_widths else "No"
print(result)
