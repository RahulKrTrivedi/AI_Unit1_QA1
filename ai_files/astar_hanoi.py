import heapq

def print_moves(moves):
    for i, (src, dst) in enumerate(moves, start=1):
        print(f"Step {i}: Move disk from {src} to {dst}")

# State is (source, auxiliary, target) as strings of disks, smallest disk = '1'
initial = ("123", "", "")
goal = ("", "", "123")

def heuristic(state):
    # Number of disks not yet on target peg
    src, aux, dst = state
    return len(src) + len(aux)

def get_neighbors(state):
    src, aux, dst = state
    pegs = [src, aux, dst]
    neighbors = []

    for i in range(3):
        if not pegs[i]:
            continue
        disk = pegs[i][-1]
        for j in range(3):
            if i == j:
                continue
            if not pegs[j] or pegs[j][-1] > disk:
                new_pegs = pegs.copy()
                new_pegs[i] = new_pegs[i][:-1]
                new_pegs[j] = new_pegs[j] + disk
                new_state = tuple(new_pegs)
                move = (chr(65+i), chr(65+j))
                neighbors.append((new_state, move))
    return neighbors

def astar_hanoi():
    pq = []
    heapq.heappush(pq, (heuristic(initial), 0, initial, []))
    visited = set()

    while pq:
        f, g, state, moves = heapq.heappop(pq)

        if state == goal:
            print_moves(moves)
            return

        if state in visited:
            continue
        visited.add(state)

        for new_state, move in get_neighbors(list(state)):
            if tuple(new_state) in visited:
                continue
            new_moves = moves + [move]
            new_g = g + 1
            new_f = new_g + heuristic(tuple(new_state))
            heapq.heappush(pq, (new_f, new_g, tuple(new_state), new_moves))

astar_hanoi()
