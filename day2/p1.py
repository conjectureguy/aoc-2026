with open("in.txt") as f:
    s = f.read().strip()

t = "roygbv"
i = 0

for c in s:
    while t[i % 6] != c:
        i += 1
    i += 1

print(i - 1)