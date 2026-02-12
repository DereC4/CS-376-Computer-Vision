import sys

def solve():
    input_data = sys.stdin.read().split()
    
    if not input_data:
        return

    iterator = iter(input_data)
    
    try:
        n = int(next(iterator))
    except StopIteration:
        return
    grid = []
    for _ in range(n):
        row = []
        for _ in range(n):
            row.append(int(next(iterator)))
        grid.append(row)

    unique_couples = 0
    for i in range(n):
        for j in range(i + 1, n):
            if grid[i][j] == 1 and grid[j][i] == 1:
                unique_couples += 1

    print(unique_couples)

if __name__ == "__main__":
    solve()