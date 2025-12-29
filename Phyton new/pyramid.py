n = int(input('::'))
row = "*"

while n > 0:
    print(" " * n + row)
    row += "**"
    n -= 1