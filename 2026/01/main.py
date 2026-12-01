
def get_input():
    with open('puzzleInput.txt', 'r') as f:
        lines = f.read().rstrip().split('\n')
        # turn strings to ints
        lines = list(map(int, lines))
    return lines


def main():
    puzzle_input = get_input()
    # print(puzzle_input)

    print(f'Part1: {part1(puzzle_input)}')
    print(f'Part2: {part2(puzzle_input)}')


def part1(puzzle):
    numbers = count_numbers(puzzle)

    # sort list by highest amount first
    numbers.sort(key=lambda x: x['count'], reverse=True)
    # print(numbers)

    return numbers[0]['number'] * numbers[1]['number'] * numbers[2]['number']


def part2(puzzle):
    numbers = count_numbers(puzzle)

    # sort list by lowest amount first
    numbers.sort(key=lambda x: x['count'], reverse=False)
    # print(numbers)

    return numbers[0]['number'] * numbers[1]['number'] * numbers[2]['number']


def count_numbers(puzzle):
    """
    First goes through the puzzle input and gets individual numbers, then counts the amount for each number
    :param puzzle: raw puzzle input
    :return: list of dictionaries, each containing a number and its count in the puzzle input
    """
    numbers = []
    for number in puzzle:
        if number not in numbers:
            numbers.append(number)

    # Replace each number in the numbers[] list with a dictionary including the number's count in the puzzle input
    for i in range(len(numbers)):
        count = puzzle.count(numbers[i])
        numbers[i] = {
            'number': numbers[i],
            'count': count
        }
    return numbers


if __name__ == '__main__':
    main()
