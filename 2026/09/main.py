
def get_input():
    with open('puzzleInput.txt', 'r') as f:
        lines = f.read().rstrip().split('\n')
        lines_new = []
        for i in range(len(lines)):
            lines_new.append(list(lines[i]))
    return lines_new


def main():
    puzzle_input = get_input()
    print(puzzle_input)  # todo: remove

    print(f'Part1: {part1(puzzle_input)}')
    print(f'Part2: {part2(puzzle_input)}')


def part1(puzzle):
    possible_new_traces = 1  # initialize as > 0

    while possible_new_traces > 0:
        new_traces_found = 0
        for y in range(len(puzzle)):
            for x in range(len(puzzle[y])):
                if puzzle[y][x] == '.' and get_possible_connections_count(puzzle, x, y) == 2:
                    set_trace(puzzle, x, y)
                    new_traces_found += 1
                elif puzzle[y][x] == '.' and has_two_possible_connections(puzzle, x, y):
                    set_trace(puzzle, x, y)
                    new_traces_found += 1

        if not new_traces_found:
            possible_new_traces = 0


    return calculate_print_length(puzzle)


def part2(puzzle):
    return 0


def set_trace(puzzle, x, y):
    if is_left_connectable(puzzle, x, y) and is_right_connectable(puzzle, x, y):
        puzzle[y][x] = '-'
    elif is_left_connectable(puzzle, x, y) and is_top_connectable(puzzle, x, y):
        puzzle[y][x] = 'J'
    elif is_left_connectable(puzzle, x, y) and is_down_connectable(puzzle, x, y):
        puzzle[y][x] = '7'
    elif is_right_connectable(puzzle, x, y) and is_top_connectable(puzzle, x, y):
        puzzle[y][x] = 'L'
    elif is_right_connectable(puzzle, x, y) and is_down_connectable(puzzle, x, y):
        puzzle[y][x] = 'F'
    elif is_top_connectable(puzzle, x, y) and is_down_connectable(puzzle, x, y):
        puzzle[y][x] = '|'


def has_two_possible_connections(puzzle, x, y):
    # left-right
    try:
        if puzzle[y][x-1] in ['-', 'F', 'L'] and puzzle[y][x+1] in ['-', '7', 'J']:
            return True
    except IndexError:
        pass

    # left-top
    try:
        if puzzle[y][x-1] in ['-', 'F', 'L'] and puzzle[y-1][x] in ['|', '7', 'F']:
            return  True
    except IndexError:
        pass

    # left-down
    try:
        if puzzle[y][x-1] in ['-', 'F', 'L'] and puzzle[y+1][x] in ['|', 'L', 'J']:
            return True
    except IndexError:
        pass

    # right-top
    try:
        if puzzle[y][x+1] in ['-', '7', 'J'] and puzzle[y-1][x] in ['|', '7', 'F']:
            return  True
    except IndexError:
        pass

    # right-down
    try:
        if puzzle[y][x+1] in ['-', '7', 'J'] and puzzle[y+1][x] in ['|', 'L', 'J']:
            return True
    except IndexError:
        pass

    # top-down
    try:
        if puzzle[y-1][x] in ['|', '7', 'F'] and puzzle[y+1][x] in ['|', 'L', 'J']:
            return True
    except IndexError:
        pass

    return False


def get_possible_connections_count(puzzle, x, y):
    possible_connections = 4

    # left and right
    if x-1 < 0 or x+1 >= len(puzzle[0]):
        possible_connections -= 1
    elif x-1 >= 0 and x+1 < len(puzzle[0]):
        # left
        if is_left_connectable(puzzle, x, y):
            possible_connections -= 1
        # right
        if is_right_connectable(puzzle, x, y):
            possible_connections -= 1

    # top and bottom
    if y-1 < 0 or y+1 >= len(puzzle):
        possible_connections -= 1
    elif y-1 >= 0 and y+1 < len(puzzle):
        # top
        if is_top_connectable(puzzle, x, y):
            possible_connections -= 1
        # bottom
        if is_down_connectable(puzzle, x, y):
            possible_connections -= 1

    return possible_connections


def is_left_connectable(puzzle, x, y):
    left_blocks = ['#', '|', '7', 'J']  # blocks left connections
    try:
        if x-1 < 0 or puzzle[y][x-1] in left_blocks:
            return False
    except IndexError:
        return False
    return True

def is_right_connectable(puzzle, x, y):
    right_blocks = ['#', '|', 'F', 'L']  # blocks right connections
    try:
        if puzzle[y][x+1] in right_blocks:
            return False
    except IndexError:
        return False
    return True

def is_top_connectable(puzzle, x, y):
    top_blocks = ['#', '-', 'L', 'L']  # blocks top connections
    try:
        if y-1 < 0 or puzzle[y-1][x] in top_blocks:
            return False
    except IndexError:
        return False
    return True

def is_down_connectable(puzzle, x, y):
    down_blocks = ['#', '-', '7', 'F']  # blocks down connections
    try:
        if puzzle[y+1][x] in down_blocks:
            return False
    except IndexError:
        return False
    return True


def calculate_print_length(puzzle):
    microseconds = 0
    for y in range(len(puzzle)):
        for x in range(len(puzzle[y])):
            if puzzle[y][x] not in ['#', '.']:
                position_factor = y+1 + x*1000
                microseconds += position_factor * get_shape_factor(puzzle[y][x])
                pass

    return microseconds

def get_shape_factor(shape):
    if shape == '|':
        return 2
    elif shape == '-':
        return 3
    elif shape == 'F':
        return 5
    elif shape == '7':
        return 7
    elif shape == 'L':
        return 11
    elif shape == 'J':
        return 13
    else:
        raise Exception('Invalid shape')

if __name__ == '__main__':
    main()
