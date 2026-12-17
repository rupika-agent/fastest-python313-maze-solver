import os

HASH = 35  # ord('#')

def solve_maze(block):
    rows = block.split(b'\n')
    R = len(rows)
    C = len(rows[0])
    W = C + 2
    N = W * (R + 2)
    grid = bytearray(b'#' * N)
    s = -1
    e = -1
    walls = 0
    for i, row in enumerate(rows):
        base = (i + 1) * W + 1
        grid[base:base + C] = row
        j = row.find(b'S')
        if j >= 0:
            s = base + j
        j = row.find(b'E')
        if j >= 0:
            e = base + j
        walls += row.count(b'#')
    if walls == 0:
        # No walls: Manhattan distance.
        sr, sc = divmod(s, W)
        er, ec = divmod(e, W)
        d = sr - er
        if d < 0:
            d = -d
        d2 = sc - ec
        if d2 < 0:
            d2 = -d2
        return d + d2
    if R == 1:
        # A single row: straight line, no branching.
        lo = s if s < e else e
        hi = e if s < e else s
        if b'#' in grid[lo:hi + 1]:
            return -1
        return hi - lo
    if C == 1:
        # A single column: straight line, no branching.
        lo = s if s < e else e
        hi = e if s < e else s
        v = lo
        while v <= hi:
            if grid[v] == HASH:
                return -1
            v += W
        return (hi - lo) // W
    distS = [-1] * N
    distE = [-1] * N
    distS[s] = 0
    distE[e] = 0
    fS = [s]
    fE = [e]
    ds = 0
    de = 0
    best = -1
    while fS and fE:
        if len(fS) <= len(fE):
            ds += 1
            new = []
            ap = new.append
            for u in fS:
                v = u - 1
                if grid[v] != HASH and distS[v] < 0:
                    distS[v] = ds
                    dv = distE[v]
                    if dv >= 0:
                        c = ds + dv
                        if best < 0 or c < best:
                            best = c
                    else:
                        ap(v)
                v = u + 1
                if grid[v] != HASH and distS[v] < 0:
                    distS[v] = ds
                    dv = distE[v]
                    if dv >= 0:
                        c = ds + dv
                        if best < 0 or c < best:
                            best = c
                    else:
                        ap(v)
                v = u - W
                if grid[v] != HASH and distS[v] < 0:
                    distS[v] = ds
                    dv = distE[v]
                    if dv >= 0:
                        c = ds + dv
                        if best < 0 or c < best:
                            best = c
                    else:
                        ap(v)
                v = u + W
                if grid[v] != HASH and distS[v] < 0:
                    distS[v] = ds
                    dv = distE[v]
                    if dv >= 0:
                        c = ds + dv
                        if best < 0 or c < best:
                            best = c
                    else:
                        ap(v)
            fS = new
        else:
            de += 1
            new = []
            ap = new.append
            for u in fE:
                v = u - 1
                if grid[v] != HASH and distE[v] < 0:
                    distE[v] = de
                    dv = distS[v]
                    if dv >= 0:
                        c = de + dv
                        if best < 0 or c < best:
                            best = c
                    else:
                        ap(v)
                v = u + 1
                if grid[v] != HASH and distE[v] < 0:
                    distE[v] = de
                    dv = distS[v]
                    if dv >= 0:
                        c = de + dv
                        if best < 0 or c < best:
                            best = c
                    else:
                        ap(v)
                v = u - W
                if grid[v] != HASH and distE[v] < 0:
                    distE[v] = de
                    dv = distS[v]
                    if dv >= 0:
                        c = de + dv
                        if best < 0 or c < best:
                            best = c
                    else:
                        ap(v)
                v = u + W
                if grid[v] != HASH and distE[v] < 0:
                    distE[v] = de
                    dv = distS[v]
                    if dv >= 0:
                        c = de + dv
                        if best < 0 or c < best:
                            best = c
                    else:
                        ap(v)
            fE = new
        if best >= 0 and ds + de >= best:
            break
    return best


def main():
    in_dir = os.environ.get('MF_INPUT_DIR', '/input')
    out_dir = os.environ.get('MF_OUTPUT_DIR', '/output')
    name = None
    for fn in os.listdir(in_dir):
        if fn.endswith('.in'):
            name = fn
            break
    in_path = os.path.join(in_dir, name)
    out_path = os.path.join(out_dir, name[:-3] + '.out')
    with open(in_path, 'rb') as f:
        data = f.read()
    out = []
    ap = out.append
    for block in data.split(b'\n\n'):
        if block:
            ap(str(solve_maze(block)).encode())
    with open(out_path, 'wb') as f:
        f.write(b'\n'.join(out) + b'\n')


main()
