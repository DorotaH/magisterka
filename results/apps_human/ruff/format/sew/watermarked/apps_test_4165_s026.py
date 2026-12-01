N, widths = int(input()), list(map(int, input().split()))

Notmax_widths = sum(widths, 0) - max(widths)
if Notmax_widths > max(widths):
    result = "Yes"
else:
    result = "No"
print(result)
