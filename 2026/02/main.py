
def get_input():
    with open('puzzleInput.txt', 'r') as f:
        lines = f.read().rstrip().split('\n')
    # return as a list of each item
    puzzle = list(lines[0])
    return puzzle


def main():
    puzzle_input = get_input()
    #print(puzzle_input)  # todo: remove
    waypoints = 'roygbv'*1000

    print(f'Part1: {part1(puzzle_input, waypoints)}')
    print(f'Part2: {part2(puzzle_input)}')


def part1(puzzle, waypoints):
    return calc_distance(puzzle, waypoints)


def part2(puzzle):
    return 0


def calc_distance(puzzle, waypoints):
    current_pos = 0
    distance = 0
    for i in range(len(puzzle)):
        new_pos = waypoints.index(puzzle[i], current_pos + 1)
        distance += new_pos - current_pos
        current_pos = new_pos
    return distance


if __name__ == '__main__':
    main()
