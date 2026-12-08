
def get_input():
    with open('puzzleInput.txt', 'r') as f:
        lines = f.read().rstrip().split()
        # strip away brackets for each instruction
        for i in range(len(lines)):
            lines[i] = lines[i].strip('[]')
    return lines


def main():
    puzzle_input = get_input()
    print(puzzle_input)  # todo: remove

    print(f'Part1: {part1(puzzle_input)}')
    print(f'Part2: {part2(puzzle_input)}')


def part1(puzzle):
    screen = '0'
    return 0


def part2(puzzle):
    return 0


def append_num(screen, instruction):
    if screen == '0':
        screen = instruction
    else:
        screen += instruction
    return screen


def multiply(screen, instruction):
    instruction = instruction.strip('*')
    tmp = int(screen) * int(instruction)
    return str(tmp)


def divide(screen, instruction):
    instruction = instruction.strip('/')
    tmp = int(screen) / int(instruction)
    return str(int(tmp))


def change_num(screen, instruction):
    instruction = instruction.split('->')
    new_screen = ''
    for digit in screen:
        if digit == instruction[0]:
            new_screen += instruction[1]
        else:
            new_screen += digit
    return screen


def octal(screen):
    new_num = oct(int(screen))
    return str(new_num).lstrip('0o')


def remove(screen):
    if len(screen) == 1:
        return '0'
    return screen[:-1]


if __name__ == '__main__':
    main()
