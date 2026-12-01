
def get_input():
    with open('puzzleInput.txt', 'r') as f:
        lines = f.read().rstrip().split('\n')
        # turn strings to ints
        # lines = list(map(int, lines))
    return lines


def main():
    puzzle_input = get_input()
    print(puzzle_input)  # todo: remove

    print(f'Part1: {part1(puzzle_input)}')
    print(f'Part2: {part2(puzzle_input)}')


def part1(puzzle):
    return 0


def part2(puzzle):
    return 0


if __name__ == '__main__':
    main()
