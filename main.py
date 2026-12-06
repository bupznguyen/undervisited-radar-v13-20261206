import json, math, os

f = os.listdir('/input')[0]
qs, out = [], []
for g in json.load(open('/input/' + f))['games']:
    i, *_, v, c, e, _, d = g.values()
    if v >= 25000: qs.append((sum(d[-7:]) + 1) / (sum(d[:7]) + 1))
    else:
        s = sum(d[-7:]) / max(1, 1e5 - v)
        out.append((-s, i))
q = 0
json.dump([i for s, i in sorted(out)[:10]], open('/output/' + f[:-2] + 'out', 'w'))
