import os
import sys


def bfs(block, budget=0):
    """Bidirectional BFS on the raw byte grid.

    The newline at the end of each row is itself a wall cell, so the flat
    index neighbours i-1 / i+1 can never wrap into the next row.  One pad
    row of '#' appended at the bottom also covers the top edge: i-W for a
    first-row cell is a negative index, which lands in that pad row.
    Visited cells are marked in place (1 = from S, 2 = from E); the
    smaller frontier is expanded each level.  Returns None only when a
    positive visited-cell budget is exceeded (used as a probe).
    """
    w = block.find(10) + 1
    if w == 0:
        w = len(block) + 1
    g = bytearray(block)
    g += b"\n"
    g += b"#" * w
    s = g.find(83)  # 'S'
    e = g.find(69)  # 'E'
    if s < 0 or e < 0:
        return -1
    g[s] = 1
    g[e] = 2
    fa = [s]
    fb = [e]
    da = db = seen = 0
    while fa and fb:
        if len(fa) <= len(fb):
            da += 1
            nf = []
            ap = nf.append
            for i in fa:
                j = i - 1
                c = g[j]
                if c == 46:  # '.'
                    g[j] = 1
                    ap(j)
                elif c == 2:
                    return da + db
                j = i + 1
                c = g[j]
                if c == 46:
                    g[j] = 1
                    ap(j)
                elif c == 2:
                    return da + db
                j = i - w
                c = g[j]
                if c == 46:
                    g[j] = 1
                    ap(j)
                elif c == 2:
                    return da + db
                j = i + w
                c = g[j]
                if c == 46:
                    g[j] = 1
                    ap(j)
                elif c == 2:
                    return da + db
            fa = nf
        else:
            db += 1
            nf = []
            ap = nf.append
            for i in fb:
                j = i - 1
                c = g[j]
                if c == 46:
                    g[j] = 2
                    ap(j)
                elif c == 1:
                    return da + db
                j = i + 1
                c = g[j]
                if c == 46:
                    g[j] = 2
                    ap(j)
                elif c == 1:
                    return da + db
                j = i - w
                c = g[j]
                if c == 46:
                    g[j] = 2
                    ap(j)
                elif c == 1:
                    return da + db
                j = i + w
                c = g[j]
                if c == 46:
                    g[j] = 2
                    ap(j)
                elif c == 1:
                    return da + db
            fb = nf
        if budget:
            seen += len(nf)
            if seen > budget:
                return None
    return -1


def dial(block):
    """A* with a Manhattan heuristic and Dial buckets.

    On a unit-cost grid every step changes the Manhattan distance by
    exactly one, so a neighbour's f is either the current f (stepping
    toward E) or f+2 (stepping away).  Two rotating lists therefore
    replace a heap entirely.  This wins big on mostly-open grids, where
    plain BFS would flood a whole diamond of cells.
    """
    w = block.find(10) + 1
    if w == 0:
        w = len(block) + 1
    g = bytearray(block)
    g += b"\n"
    g += b"#" * w
    s = g.find(83)
    e = g.find(69)
    if s < 0 or e < 0:
        return -1
    er, ec = divmod(e, w)
    sr, sc = divmod(s, w)
    dist = [-1] * len(g)
    dist[s] = 0
    f = abs(sr - er) + abs(sc - ec)
    cur = [s]
    nxt = []
    while cur:
        while cur:
            i = cur.pop()
            d = dist[i]
            r, c = divmod(i, w)
            if d + abs(r - er) + abs(c - ec) != f:
                continue  # stale bucket entry, a better g already won
            if i == e:
                return d
            g[i] = 1  # closed
            nd = d + 1
            hr = abs(r - er)
            hc = abs(c - ec)
            j = i - 1
            ch = g[j]
            if ch == 46 or ch == 69:
                if dist[j] < 0 or nd < dist[j]:
                    dist[j] = nd
                    (cur if nd + hr + abs(c - 1 - ec) == f else nxt).append(j)
            j = i + 1
            ch = g[j]
            if ch == 46 or ch == 69:
                if dist[j] < 0 or nd < dist[j]:
                    dist[j] = nd
                    (cur if nd + hr + abs(c + 1 - ec) == f else nxt).append(j)
            j = i - w
            ch = g[j]
            if ch == 46 or ch == 69:
                if dist[j] < 0 or nd < dist[j]:
                    dist[j] = nd
                    (cur if nd + abs(r - 1 - er) + hc == f else nxt).append(j)
            j = i + w
            ch = g[j]
            if ch == 46 or ch == 69:
                if dist[j] < 0 or nd < dist[j]:
                    dist[j] = nd
                    (cur if nd + abs(r + 1 - er) + hc == f else nxt).append(j)
        cur, nxt = nxt, []
        f += 2
    return -1


def solve(block):
    # Mostly-open grids favour A*, but A* alone would flood the whole
    # start component when E sits in a sealed pocket.  So on open grids
    # first probe with a budgeted bidirectional BFS: it settles sealed
    # pockets and short paths cheaply, and only a genuinely large open
    # search falls through to A*.
    if len(block) > 2000 and block.count(46) * 100 > 68 * len(block):
        ans = bfs(block, 6000)
        if ans is not None:
            return ans
        return dial(block)
    return bfs(block)


def normalize(data):
    """Tolerate CRLF, spaces/commas between cells and dimension lines."""
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    if b"\r" in data:
        data = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    if b" " not in data and b"," not in data and not data[:1].isdigit():
        return data
    out = []
    for line in data.split(b"\n"):
        stripped = line.strip()
        if not stripped:
            out.append(b"")
            continue
        # A line of only digits, spaces and commas is a size/count line.
        if stripped.translate(None, b"0123456789 ,") == b"":
            continue
        out.append(line.translate(None, b" \t,"))
    return b"\n".join(out)


def main():
    data = None
    out_path = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            try:
                with open("/input/" + name, "rb") as fh:
                    data = fh.read()
            except OSError:
                data = None
            if data is not None:
                out_path = "/output/" + name[:-3] + ".out"
            break
    if data is None and names:
        # No .in file: take whatever single file /input holds.
        try:
            with open("/input/" + names[0], "rb") as fh:
                data = fh.read()
            out_path = "/output/" + names[0].rsplit(".", 1)[0] + ".out"
        except OSError:
            data = None
    if data is None:
        data = sys.stdin.buffer.read()

    answers = []
    for block in normalize(data).split(b"\n\n"):
        if block[:1] == b"\n" or block[-1:] == b"\n":
            block = block.strip(b"\n")
        if block:
            answers.append(solve(block))
    out = ("\n".join(map(str, answers)) + "\n").encode() if answers else b""

    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    written = False
    if out_path is not None:
        try:
            with open(out_path, "wb") as fh:
                fh.write(out)
            written = True
        except OSError:
            pass
    if env_dir:
        try:
            target = os.path.join(
                env_dir, os.path.basename(out_path) if out_path else "output.out"
            )
            with open(target, "wb") as fh:
                fh.write(out)
            written = True
        except OSError:
            pass
    if not written:
        sys.stdout.buffer.write(out)


if __name__ == "__main__":
    main()
