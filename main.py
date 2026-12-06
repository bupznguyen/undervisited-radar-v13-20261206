import json, math, os

f = os.listdir('/input')[0]
qs, out = [], []
for g in json.load(open('/input/' + f))['games']:
    i, *_, v, c, e, _, d = g.values()
    if v >= 25000: qs.append((sum(d[-7:]) + 1) / (sum(d[:7]) + 1))
    else:
        a = [math.log(x) for x in d if x]
        n = len(a)
        if n and (n < 4 or max(a[j] - max(2.7, a[j - 1]) for j in range(1, n)) <= 1.13):
            s = sum(a[-3:]) / min(3, n) + 96 * sum((2 * j - n + 1) * a[j] for j in range(n)) / (n * (n + 1) * (n + 2)) - (1 < n < 5) + math.log(37 / (1e5 - v) * ((c + 1) / v) ** .3 * e ** .25)
            out.append((-s, i))
q = 6 * math.log(sorted(qs)[len(qs) // 2])
json.dump([i for s, i in sorted(out)[:10] if s < q], open('/output/' + f[:-2] + 'out', 'w'))
