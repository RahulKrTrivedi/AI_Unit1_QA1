def print_moves(moves):
    for i, (src, dst) in enumerate(moves, start=1):
        print(f"Step {i}: Move disk from {src} to {dst}")

moves = []

def hanoi(n, source, auxiliary, target):
    if n == 0:
        return
    hanoi(n-1, source, target, auxiliary)
    moves.append((source, target))
    hanoi(n-1, auxiliary, source, target)

moves.clear()
hanoi(3, 'A', 'B', 'C')
print_moves(moves)
