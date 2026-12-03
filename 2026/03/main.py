
def get_input():
    with open('puzzleInput.txt', 'r') as f:
        lines = f.read().rstrip().split('\n')
    return lines


def main():
    puzzle_input = get_input()
    print(puzzle_input)  # todo: remove

    print(f'Part1: {part1(puzzle_input)}')
    print(f'Part2: {part2(puzzle_input)}')


def part1(puzzle):
    sum_squares = 0
    for line_i in range(len(puzzle)):
        puzzle_line = puzzle[line_i]
        for i_top_left in range(len(puzzle_line)):
            if puzzle_line[i_top_left] == '#':

                for i_top_right in range(i_top_left + 1, len(puzzle)):
                    if puzzle_line[i_top_right] == '#':
                        side_length = i_top_right - i_top_left
                        i_bottom = line_i + side_length
                        try:
                            if puzzle[i_bottom][i_top_left] == '#' and puzzle[i_bottom][i_top_right] == '#':
                                sum_squares += 1
                        except IndexError:
                            continue

    return sum_squares


def part2(puzzle):
    return 0


if __name__ == '__main__':
    main()
