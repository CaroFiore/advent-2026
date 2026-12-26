def find_square(grid, x: int, y: int):
    squares_found = 0
    if grid[x][y] is not "#":
        return squares_found

    index = 0
    while True:
        index += 1
        try:
            if (
                grid[x + index][y] == "#"
                and grid[x][y + index] == "#"
                and grid[x + index][y + index] == "#"
            ):
                squares_found += 1
                print(f"Found: Top left: {x},{y}  -- Top right: {x+index},{y} -- Bottom left: {x},{y + index} -- Bottom right: {x + index},{y + index} -- count: {squares_found}")
                
        except Exception as e:
            return squares_found
    

def build_zeros_grid(infile):
    grid = []
    grid_size_x = len(infile.readline())
    infile.seek(0)

    grid_size_y = 0
    for line in infile:
        grid_size_y += 1
    infile.seek(0)

    for _ in range(grid_size_x):
        row = []
        for _ in range(grid_size_y):
            row.append(0)
        grid.append(row)
    return grid, grid_size_x, grid_size_y

def build_populated_grid(infile, grid):
    y = 0
    infile.seek(0)
    for line in infile:
        x = 0
        for char in line:
            grid[x][y] = char
            x+=1
        y+=1
    return grid

with open("day3_input.txt") as infile:
    zeros_grid, x_size, y_size = build_zeros_grid(infile)
    grid = build_populated_grid(infile, zeros_grid)

    print(grid)


    square_count = 0
    for x in range(x_size):
        for y in range(y_size):
            square_count += find_square(grid, x, y)

    print(square_count)

