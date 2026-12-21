import os

# Fastest Python 3.13 Maze Shortest-Path Solver (make.fun)
# Bidirectional breadth-first search, one level at a time, always expanding
# the smaller frontier, with the four neighbour checks unrolled. The maze
# bytes stay flat: each row is followed by its newline, which acts as a
# wall on the right, the previous row's newline guards the left, and a
# padded wall row above and below stops vertical moves, so the inner loop
# needs no bounds checks. A translated bytearray marks walls (1), cells
# reached from S (2) and cells reached from E (3); two int lists hold the
# exact distance of every reached cell, so the first meeting edge gives
# the exact shortest-path length. Standard library only (os).

_WALL = bytes(1 if i in (35, 10) else 0 for i in range(256))


def solve_maze(raw, _wall=_WALL):
    nl = raw.find(b"\n")
    stride = (nl if nl >= 0 else len(raw)) + 1
    grid = b"#" * stride + raw + b"\n" + b"#" * stride
    vis = bytearray(grid.translate(_wall))
    s = grid.find(b"S")
    e = grid.find(b"E")
    n = len(grid)
    dist_a = [-1] * n
    dist_b = [-1] * n
    vis[s] = 2
    vis[e] = 3
    dist_a[s] = 0
    dist_b[e] = 0
    front_a = [s]
    front_b = [e]
    depth_a = 0
    depth_b = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            depth_a += 1
            nxt = []
            append = nxt.append
            for p in front_a:
                q = p - stride
                v = vis[q]
                if v == 0:
                    vis[q] = 2
                    dist_a[q] = depth_a
                    append(q)
                elif v == 3:
                    return depth_a + dist_b[q]
                q = p + stride
                v = vis[q]
                if v == 0:
                    vis[q] = 2
                    dist_a[q] = depth_a
                    append(q)
                elif v == 3:
                    return depth_a + dist_b[q]
                q = p - 1
                v = vis[q]
                if v == 0:
                    vis[q] = 2
                    dist_a[q] = depth_a
                    append(q)
                elif v == 3:
                    return depth_a + dist_b[q]
                q = p + 1
                v = vis[q]
                if v == 0:
                    vis[q] = 2
                    dist_a[q] = depth_a
                    append(q)
                elif v == 3:
                    return depth_a + dist_b[q]
            front_a = nxt
        else:
            depth_b += 1
            nxt = []
            append = nxt.append
            for p in front_b:
                q = p - stride
                v = vis[q]
                if v == 0:
                    vis[q] = 3
                    dist_b[q] = depth_b
                    append(q)
                elif v == 2:
                    return depth_b + dist_a[q]
                q = p + stride
                v = vis[q]
                if v == 0:
                    vis[q] = 3
                    dist_b[q] = depth_b
                    append(q)
                elif v == 2:
                    return depth_b + dist_a[q]
                q = p - 1
                v = vis[q]
                if v == 0:
                    vis[q] = 3
                    dist_b[q] = depth_b
                    append(q)
                elif v == 2:
                    return depth_b + dist_a[q]
                q = p + 1
                v = vis[q]
                if v == 0:
                    vis[q] = 3
                    dist_b[q] = depth_b
                    append(q)
                elif v == 2:
                    return depth_b + dist_a[q]
            front_b = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = [str(solve_maze(m)) for m in data.rstrip(b"\n").split(b"\n\n")]
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


main()
