with open(0) as f:
    C = "".join(f.read().split())
print("YES" if C[::-1] == C else "NO")
