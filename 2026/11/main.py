
def get_input():
    with open('puzzleInput.txt', 'r') as f:
        lines = f.read().rstrip().split('\n')
        # strip "acc = " from beginning of each line
        lines_new = []
        for line in lines:
            lines_new.append(line.split(' = ')[1])
    return lines_new


def main():
    puzzle_input = get_input()
    print(puzzle_input)  # todo: remove

    print(f'Part1: {part1(puzzle_input)}')
    print(f'Part2: {part2(puzzle_input)}')


def part1(puzzle):
    acc = 2026

    for instruction in puzzle:
        # check if instruction is run
        if should_instruction_run(instruction, acc):
            # run instruction
            acc = run_instruction(instruction, acc)
            pass

    return acc


def part2(puzzle):
    return 0


def should_instruction_run(instruction, acc):
    if not 'if' in instruction:
        return True
    calculation, condition = instruction.split(' if ')

    if '<' in condition:
        condition_num = int(condition.split(' < ')[1])
        if acc < condition_num:
            return True
        return False

    if '>' in condition:
        condition_num = int(condition.split(' > ')[1])
        if acc > condition_num:
            return True
        return False

    raise Exception(f'Could not check if instruction should run for "{instruction}".')

def run_instruction(instruction: str, acc):
    if 'if' in instruction:
        instruction = instruction.split(' if ')[0]
        pass

    if 'acc + ' in instruction:
        add_num = int(instruction.split(' + ')[1])
        return acc + add_num

    if ' - acc' in instruction:
        sub_num = int(instruction.split(' - ')[0])
        return sub_num - acc

    raise Exception(f'Could not run instruction for "{instruction}"')

if __name__ == '__main__':
    main()
