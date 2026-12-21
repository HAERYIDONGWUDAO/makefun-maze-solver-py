import os

# Maze shortest path for the make.fun Python 3.13 speed bounty.
#
# Strategy: meet in the middle. Grow a breadth-first wave from the start
# cell and another from the goal cell, always expanding whichever wave is
# currently narrower, one whole level at a time. Because both waves move
# in unit steps, the first edge that touches the other wave closes a
# shortest route, and its length is the sum of the two known distances.
#
# Layout trick: keep the maze as one flat bytes object. Every row ends
# with a newline byte, and newlines are treated as walls, so stepping
# left or right can never wrap into the neighbouring row. One extra
# wall row is glued above and below, which likewise absorbs vertical
# steps. With those guards in place the expansion loop needs no bounds
# tests at all: it only inspects a state byte per neighbour.
#
# State bytes: 1 means wall, 2 means claimed by the start wave, 3 means
# claimed by the goal wave, 0 means still free. Two parallel lists store
# the exact distance at which each claimed cell was reached, which is
# what makes the meeting-edge total exact rather than an estimate.

_TRANSLATE = bytes(1 if byte in (35, 10) else 0 for byte in range(256))


def shortest(raw, table=_TRANSLATE):
    cut = raw.find(b"\n")
    width = (cut if cut >= 0 else len(raw)) + 1
    board = b"#" * width + raw + b"\n" + b"#" * width
    state = bytearray(board.translate(table))
    start = board.find(b"S")
    goal = board.find(b"E")
    cells = len(board)
    from_start = [-1] * cells
    from_goal = [-1] * cells
    state[start] = 2
    state[goal] = 3
    from_start[start] = 0
    from_goal[goal] = 0
    wave_start = [start]
    wave_goal = [goal]
    level_start = 0
    level_goal = 0
    while wave_start and wave_goal:
        if len(wave_start) <= len(wave_goal):
            level_start += 1
            fresh = []
            push = fresh.append
            for pos in wave_start:
                nxt = pos - width
                mark = state[nxt]
                if mark == 0:
                    state[nxt] = 2
                    from_start[nxt] = level_start
                    push(nxt)
                elif mark == 3:
                    return level_start + from_goal[nxt]
                nxt = pos + width
                mark = state[nxt]
                if mark == 0:
                    state[nxt] = 2
                    from_start[nxt] = level_start
                    push(nxt)
                elif mark == 3:
                    return level_start + from_goal[nxt]
                nxt = pos - 1
                mark = state[nxt]
                if mark == 0:
                    state[nxt] = 2
                    from_start[nxt] = level_start
                    push(nxt)
                elif mark == 3:
                    return level_start + from_goal[nxt]
                nxt = pos + 1
                mark = state[nxt]
                if mark == 0:
                    state[nxt] = 2
                    from_start[nxt] = level_start
                    push(nxt)
                elif mark == 3:
                    return level_start + from_goal[nxt]
            wave_start = fresh
        else:
            level_goal += 1
            fresh = []
            push = fresh.append
            for pos in wave_goal:
                nxt = pos - width
                mark = state[nxt]
                if mark == 0:
                    state[nxt] = 3
                    from_goal[nxt] = level_goal
                    push(nxt)
                elif mark == 2:
                    return level_goal + from_start[nxt]
                nxt = pos + width
                mark = state[nxt]
                if mark == 0:
                    state[nxt] = 3
                    from_goal[nxt] = level_goal
                    push(nxt)
                elif mark == 2:
                    return level_goal + from_start[nxt]
                nxt = pos - 1
                mark = state[nxt]
                if mark == 0:
                    state[nxt] = 3
                    from_goal[nxt] = level_goal
                    push(nxt)
                elif mark == 2:
                    return level_goal + from_start[nxt]
                nxt = pos + 1
                mark = state[nxt]
                if mark == 0:
                    state[nxt] = 3
                    from_goal[nxt] = level_goal
                    push(nxt)
                elif mark == 2:
                    return level_goal + from_start[nxt]
            wave_goal = fresh
    return -1


def run():
    source = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    filename = os.listdir(source)[0]
    with open(os.path.join(source, filename), "rb") as handle:
        payload = handle.read()
    lines = [str(shortest(chunk)) for chunk in payload.rstrip(b"\n").split(b"\n\n")]
    output_name = filename[:-3] + ".out" if filename.endswith(".in") else filename + ".out"
    with open(os.path.join(target, output_name), "w") as handle:
        handle.write("\n".join(lines) + "\n")


run()
