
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
    possible_screens = []

    for inst_1 in puzzle:
        screen1 = '0'
        screen1 = do_instruction(screen1, inst_1)
        possible_screens.append(screen1)
        for inst_2 in puzzle:
            screen2 = do_instruction(screen1, inst_2)
            possible_screens.append(screen2)
            for inst_3 in puzzle:
                screen3 = do_instruction(screen2, inst_3)
                possible_screens.append(screen3)

    # remove duplicates with set() and return sum of individual numbers
    return get_sum(list(set(possible_screens)))


def part2(puzzle):
    return 0


def get_sum(possible_screens):
    screen_sum = 0
    for screen in possible_screens:
        screen_sum += int(screen)
    return screen_sum


def do_instruction(screen, instruction):
    if len(instruction) == 1:
        return append_num(screen, instruction)
    elif instruction.startswith('*'):
        return multiply_num(screen, instruction)
    elif instruction.startswith('/'):
        return divide_num(screen, instruction)
    elif '>' in instruction:
        return change_num(screen, instruction)
    elif instruction == 'oct':
        return octal(screen)
    elif instruction == 'bksp':
        return remove(screen)
    else:
        raise ValueError('Invalid instruction')


def append_num(screen, instruction):
    if screen == '0':
        screen = instruction
    else:
        screen += instruction
    return screen


def multiply_num(screen, instruction):
    instruction = instruction.strip('*')
    tmp = int(screen) * int(instruction)
    return str(tmp)


def divide_num(screen, instruction):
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
    return new_screen


def octal(screen):
    new_num = oct(int(screen))
    new_num = str(new_num).lstrip('0o')
    if new_num == '':
        return '0'
    return new_num


def remove(screen):
    if len(screen) == 1:
        return '0'
    return screen[:-1]


if __name__ == '__main__':
    main()
