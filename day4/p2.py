with open("in.txt") as f:
    lines = f.read().splitlines()
    s = "".join(lines)

sum = 0
def sol(s):
    n = len(s)
    ans = n
    for cur_len in range(1, n):
        good = 1
        for starting_idx in range(cur_len):
            char_set = set()
            for idx in range(starting_idx, n, cur_len):
                if s[idx] != '?':
                    char_set.add(s[idx])
            if len(char_set) > 1:
                good = 0
                break
        if good:
            ans = cur_len
            break
    return ans

print(sol(s))