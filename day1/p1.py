from collections import Counter

with open("day1/in.txt") as f:
    a = list(map(int, f.read().split()))

c = Counter(a)

ans = 1
for x, y in c.most_common(3):
    ans *= x

print(ans)