def find_square(grid, x: int, y: int):
    squares_found = 0
    if grid[x][y] != "#": # Top left corner
        return squares_found

    vec_x = 0
    vec_y = 0
    while True:
        vec_x += 1
        if vec_x + x > len(grid[0]):
            #print(f"{vec_x} + {x} is outside of index {len(grid[0])}")
            vec_x = 0
            vec_y += 1
            if vec_y + y > len(grid):
                return squares_found
            continue

        top_right_x, top_right_y = x + vec_x, y + vec_y
        bottom_left_x, bottom_left_y = x + vec_y, y + -1 * vec_x
        bottom_right_x, bottom_right_y = bottom_left_x + vec_x, bottom_left_y + vec_y

        if (top_right_x < 0
            or top_right_y < 0
            or bottom_left_x < 0
            or bottom_left_y < 0
            or bottom_right_x < 0
            or bottom_right_y < 0
        ):
            continue

        try:
            if (
                grid[top_right_x][top_right_y] == "#"
                and grid[bottom_left_x][bottom_left_y] == "#"
                and grid[bottom_right_x][bottom_right_y] == "#"
            ):
                squares_found += 1
                print(f"----- Found Square ------")
                print(f"{x}, {y}   --   {top_right_x},{top_right_y}")
                print(f"{bottom_left_x},{bottom_left_y}   --   {bottom_right_x},{bottom_right_y}")
        except Exception as e:
            pass


    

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

