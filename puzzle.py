import heapq

SIZE = 3
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)  # 0 = الخانة الفاضية

def manhattan(state):
    """h(n): مجموع بعد كل بلاطة عن مكانها الصح"""
    total = 0
    for i, tile in enumerate(state):
        if tile:
            r, c = divmod(i, SIZE)
            gr, gc = divmod(tile - 1, SIZE)
            total += abs(r - gr) + abs(c - gc)
    return total

def neighbors(state):
    zero = state.index(0)
    r, c = divmod(zero, SIZE)
    for dr, dc, move in ((-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")):
        nr, nc = r + dr, c + dc
        if 0 <= nr < SIZE and 0 <= nc < SIZE:
            new = list(state)
            j = nr * SIZE + nc
            new[zero], new[j] = new[j], new[zero]
            yield tuple(new), move  # اتجاه حركة الخانة الفاضية

def solvable(state):
    tiles = [t for t in state if t]
    inversions = sum(a > b for i, a in enumerate(tiles) for b in tiles[i + 1:])
    return inversions % 2 == 0

def astar(start):
    if not solvable(start):
        return None
    queue = [(manhattan(start), 0, start, [])]  # (f, g, state, moves)
    best_g = {start: 0}
    while queue:
        _, g, state, moves = heapq.heappop(queue)
        if state == GOAL:
            return moves
        if g > best_g[state]:
            continue
        for nxt, move in neighbors(state):
            if g + 1 < best_g.get(nxt, float("inf")):
                best_g[nxt] = g + 1
                heapq.heappush(queue, (g + 1 + manhattan(nxt), g + 1, nxt, moves + [(move, nxt)]))

def show(state):
    for i in range(0, SIZE * SIZE, SIZE):
        print(" ".join(str(t) if t else "_" for t in state[i:i + SIZE]))
    print()

if __name__ == "__main__":
    try:
        start = tuple(map(int, input("دخل 9 أرقام (0 للفاضي): ").split()))
    except ValueError:
        start = ()
    if sorted(start) != list(range(9)):
        print("لازم الأرقام من 0 لـ 8 من غير تكرار")
    else:
        solution = astar(start)
        if solution is None:
            print("الوضع ده مالوش حل")
        else:
            show(start)
            for move, state in solution:
                print(move)
                show(state)
            print(f"عدد الحركات: {len(solution)}")
