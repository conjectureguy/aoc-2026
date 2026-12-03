with open("in.txt") as f:
    lines = f.read().splitlines()

n = len(lines)
m = len(lines[0])

print(n, m)

# print((n*m)**2)
ans = 0
for i in range(n):
    for j in range(m):
        for add in range(1, n):
            if i + add >= n or j + add >= m:
                break
            if lines[i][j] == '#' and lines[i+add][j] == '#' and lines[i][j+add] == '#' and lines[i+add][j+add] == '#':
                ans += 1
print(ans)