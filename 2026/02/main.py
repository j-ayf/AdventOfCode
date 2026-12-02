
def get_input():
    with open('puzzleInput.txt', 'r') as f:
        lines = f.read().rstrip().split('\n')
    # return as a list of each item
    puzzle = list(lines[0])
    return puzzle


def main():
    puzzle_input = get_input()
    # Just create a long string repeating the pattern. super hacky but it works
    waypoints = 'roygbv'*10000

    print(f'Part1: {part1(puzzle_input, waypoints)}')
    print(f'Part2: {part2(puzzle_input, waypoints)}')


def part1(puzzle, waypoints):
    return calc_distance(puzzle, waypoints)


def part2(puzzle, waypoints):
    """
    Re-order the puzzle input to always have the farthest possible waypoint be the next one and calculate the distance
    with that.
    :param puzzle: original puzzle input
    :param waypoints: long string of waypoints just repeating long enough for the puzzle not to fail
    :return: Integer of the distance traveled
    """
    waypoint_order = 'rvbgyo'
    puzzle_new = reorder_puzzle(puzzle, waypoint_order)

    return calc_distance(puzzle_new, waypoints)


def calc_distance(puzzle, waypoints):
    """
    Calculate the distance the robot travels to reach every point in the puzzle input in order.
    :param puzzle: Puzzle input
    :param waypoints: long string of waypoints just repeating long enough for the puzzle not to fail
    :return: Integer of the distance traveled
    """
    current_pos = 0
    distance = 0
    for i in range(len(puzzle)):
        new_pos = waypoints.index(puzzle[i], current_pos + 1)
        distance += new_pos - current_pos
        current_pos = new_pos
    return distance


def reorder_puzzle(puzzle, waypoint_order):
    """
    Re-order the puzzle input according to a custom order key
    :param puzzle: original puzzle input
    :param waypoint_order: sorting key
    :return: re-ordered puzzle input
    """
    puzzle_new = puzzle.copy()
    return sorted(puzzle_new, key=lambda x: waypoint_order.index(x))


if __name__ == '__main__':
    main()
