from collections import Counter

with open("day1/in.txt") as f:
    a = list(map(int, f.read().split()))

c = Counter(a)

least = sorted(c.items(), key=lambda kv: kv[1])[:3]

ans = 1
for x, y in least:
    ans *= x

print(ans)