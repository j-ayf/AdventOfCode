
def get_input():
    with open('puzzleInput.txt', 'r') as f:
        lines = f.read().rstrip().split('\n')
    return lines


def main():
    puzzle_input = get_input()

    print(f'Part1: {part1(puzzle_input)}')
    print(f'Part2: {part2(puzzle_input)}')


def part1(puzzle):
    sum_squares = 0
    for line_i in range(len(puzzle)):
        puzzle_line = puzzle[line_i]
        for i_top_left in range(len(puzzle_line)):
            if puzzle_line[i_top_left] == '#':

                for i_top_right in range(i_top_left + 1, len(puzzle_line)):
                    if puzzle_line[i_top_right] == '#':
                        if has_corner_3_4([line_i, i_top_left], [line_i, i_top_right], puzzle, len(puzzle)):
                            sum_squares += 1

    return sum_squares


def part2(puzzle):
    sum_squares = 0
    for line_i in range(len(puzzle)):
        puzzle_line_i = puzzle[line_i]
        for i_corner1 in range(len(puzzle_line_i)):
            if puzzle_line_i[i_corner1] == '#':
                coord1 = [line_i, i_corner1]
                # Check current line for other trees
                for i_corner2 in range(i_corner1 + 1, len(puzzle_line_i)):
                    if puzzle_line_i[i_corner2] == '#':
                        coord2 = [line_i, i_corner2]
                        if has_corner_3_4(coord1, coord2, puzzle, len(puzzle)):
                            sum_squares += 1

                # check other lines as well for trees
                for line_j in range(line_i+1, len(puzzle)):
                    puzzle_line_j = puzzle[line_j]
                    for i_corner2 in range(len(puzzle_line_j)):
                        if puzzle_line_j[i_corner2] == '#':
                            coord2 = [line_j, i_corner2]
                            if has_corner_3_4(coord1, coord2, puzzle, len(puzzle)):
                                sum_squares += 1

    # it's counting every square twice, so just divide by 2 lol
    return int(sum_squares / 2)


def has_corner_3_4(coord1, coord2, puzzle, puzzle_length):
    """
    Calculates from 2 corners the coordinates of the other 2 corners and checks whether they are within the index borders
    :param coord1: first found coordinate
    :param coord2: second found coordinate
    :param puzzle: raw puzzle input
    :param puzzle_length: side length of the puzzle
    :return: Boolean whether the square can exist, no matter the orientation
    """
    x_diff = coord2[0] - coord1[0]
    y_diff = coord2[1] - coord1[1]

    coord3 = [coord1[0] + y_diff, coord1[1] - x_diff]
    coord4 = [coord2[0] + y_diff, coord2[1] - x_diff]

    # check for out of bounds index
    if coord3[0] >= puzzle_length or coord4[0] >= puzzle_length:
        return False
    if coord3[1] >= puzzle_length or coord4[1] >= puzzle_length:
        return False
    if coord3[0] < 0 or coord3[1] < 0 or coord4[0] < 0 or coord4[1] < 0:
        return False

    # coord3
    if puzzle[coord3[0]][coord3[1]] == '#':
        # coord4
        if puzzle[coord4[0]][coord4[1]] == '#':
            return True

    return False


if __name__ == '__main__':
    main()
