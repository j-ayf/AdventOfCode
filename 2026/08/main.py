
def get_input():
    with open('puzzleInput.txt', 'r') as f:
        lines = f.read().rstrip().split('\n')
        seed = list(lines[0].lstrip('Sed: '))
        start = int(lines[1].lstrip('Password t:'))
        length = int(lines[2].lstrip('Password length:'))
    return seed, start, length


def main():
    puzzle_input = get_input()
    print(puzzle_input)  # todo: remove
    seed = puzzle_input[0]
    start = puzzle_input[1]
    length = puzzle_input[2]

    print(f'Part1: {part1(seed, start, length)}')
    print(f'Part2: {part2(seed, start, length)}')


def part1(seed, start, length):
    password = ''
    n = 1

    while len(seed) <= start+length:
        i = n-1
        for letter in get_letters_to_copy(seed, i, n):
            seed.append(letter)
        n += 1

    for i in range(start-1, start-1+length):
        password += seed[i]

    return password


def part2(seed, start, length):
    return 0


def get_letters_to_copy(seed, start_position, amount):
    letters = []
    for i in range(start_position, start_position +amount):
        letters.append(seed[i])
    letters.reverse()
    return letters


if __name__ == '__main__':
    main()
