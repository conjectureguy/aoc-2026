with open("in.txt") as f:
    lines = f.read().splitlines()

n = len(lines)
m = len(lines[0])

print(n, m)

def good(i, j):
    return 0 <= i < n and 0 <= j < m and lines[i][j] == '#'

# print((n*m)**2)
ans = 0
for i in range(n):
    for j in range(m):
        if not good(i, j):
            continue
        for di in range(-n, n):
            for dj in range(-m, m):
                if di == 0 and dj == 0:
                    continue
                if good(i, j) and good(i + di, j + dj) and good(i + di + dj, j + dj - di) and good(i + dj, j - di):
                    ans += 1
print(ans // 4)