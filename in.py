MOD = 10**9 + 7

def p1(n):
    dp = {(0, 0): 1, (1, 1): 1, (2, 0): 1}
    for _ in range(n - 1):
        nd = {}
        for (last, p), v in dp.items():
            for c in (0, 1, 2):
                if c == 0 and last == 0:
                    continue
                key = (c, p ^ (c & 1))
                nd[key] = (nd.get(key, 0) + v) % MOD
        dp = nd
    return sum(v for (l, p), v in dp.items() if p == 0) % MOD

n = int(input())
print(p1(n))    

               