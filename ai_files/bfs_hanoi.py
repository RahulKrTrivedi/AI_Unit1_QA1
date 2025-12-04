from collections import deque

def print_moves(moves):
    for i, (src, dst) in enumerate(moves, start=1):
        print(f"Step {i}: Move disk from {src} to {dst}")

# We treat each state as (source, auxiliary, target) towers
# BFS over (n, source, auxiliary, target) subproblems
def bfs_hanoi(n):
    # Queue holds tuples: (n, source, auxiliary, target, moves_so_far)
    start = (n, 'A', 'B', 'C', [])
    queue = deque([start])

    while queue:
        n, src, aux, dst, moves = queue.popleft()

        if n == 0:
            # When no disks remain, print the moves and stop
            print_moves(moves)
            return

        # In normal recursive Hanoi:
        # 1) hanoi(n-1, src, dst, aux)
        # 2) move largest disk src -> dst
        # 3) hanoi(n-1, aux, src, dst)
        #
        # Here we push these three steps into a queue (BFS order)

        # Step 3
        queue.append((n-1, aux, src, dst, moves + [(src, dst)]))

        # Step 2 (move largest disk)
        queue.append((0, src, aux, dst, moves + [(src, dst)]))

        # Step 1
        queue.append((n-1, src, dst, aux, moves))

bfs_hanoi(3)
