from collections import Counter

with open("in.txt") as f:
    s = f.read().strip()

t = "roygbv"
c = Counter(s)
ans = 6 * len(s)
done = {0}
i = 0

while True:
    for k in range(1, 6):
        j = (i - k) % 6
        if c[t[j]] and j not in done:
            ans -= k
            done.add(j)
            i = j
            break
    else:
        break

print(ans)