
def get_input():
    with open('puzzleInput.txt', 'r') as f:
        lines = f.read().rstrip().split('\n')
        # turn strings to ints
        # lines = list(map(int, lines))
    return lines


class Coordinate:
    def __init__(self, name, x: int=None, y: int=None, between: list = None, from_coord: list = None):
        self.name = name
        self.x = x
        self.y = y
        self.between = between
        self.from_coord = from_coord

    def __repr__(self):
        if self.x and self.y:
            return f'({self.name}, x: {self.x}, y: {self.y})'
        elif self.between:
            return f'({self.name}, between: {self.between})'
        else:
            return f'({self.name}, from: {self.from_coord})'


def main():
    puzzle_input = get_input()
    print(puzzle_input)  # todo: remove
    global all_coords
    all_coords = start_get_all_coords(puzzle_input)
    known_coords = start_get_known_coords()

    print(f'Part1: {part1(known_coords)}')
    print(f'Part2: {part2(puzzle_input)}')

    print(all_coords)
    print(known_coords)


def part1(known_coords):
    for entry in all_coords:
        if entry.name == 'SHOVEL':
            shovel = find_coord(entry, known_coords)
            break
    return shovel


def part2(puzzle):
    return 0


def start_get_known_coords():
    known_coords = []
    x = all_coords
    for coord in all_coords:
        if coord.x and coord.y:
            known_coords.append(coord)
    return known_coords


def start_get_all_coords(puzzle):
    coords = []
    for line in puzzle:
        if 'is at' in line:
            full_coord = line.split(' is at ')
            coord = full_coord[1].split(',')
            x = int(coord[0])
            y = int(coord[1])
            coords.append(Coordinate(name=full_coord[0], x=x, y=y))
        elif 'from' in line:
            l = line.split()
            coord_name = l[0]
            from_name = l[4]
            from_coords = l[2]
            from1, from2 = from_coords.split(',')
            from1, from2 = clean_from(from1, from2)
            coords.append(Coordinate(name=coord_name, from_coord=[from_name, [from1, from2]]))
        elif 'between' in line:
            l = line.split()
            coord_name = l[0]
            between1, between2 = l[3], l[5]
            coords.append(Coordinate(name=coord_name, between=[between1, between2]))
        else:
            raise Exception('This should never happen')

    return coords


def is_known(coord_name, known_coords):
    for coord in known_coords:
        if coord_name == coord.name:
            return True
    return False


def find_coord(start_coord: Coordinate, known_coords):
    # recursion?
    if start_coord.between:
        new_coord = get_between(start_coord, known_coords)
    else:
        new_coord = get_from(start_coord, known_coords)
    return new_coord


def get_between(entry, known_coords):
    coord_name1, coord_name2 = entry.between[0], entry.between[1]

    if not is_known(coord_name1, known_coords):
        coord1 = find_coord(get_coord_obj(coord_name1), known_coords)
    else:
        coord1 = get_coord_obj(coord_name1)
    if not is_known(coord_name2, known_coords):
        coord2 = find_coord(get_coord_obj(coord_name2), known_coords)
    else: coord2 = get_coord_obj(coord_name2)

    # todo: debugging currently gets D as second coord instead of C
    entry.x = (coord1.x + coord2.x) / 2
    entry.y = (coord1.y + coord2.y) / 2
    known_coords.append(entry)

    return entry


def get_coord_obj(coord_name):
    for coord in all_coords:
        if coord_name == coord.name:
            return coord
    return None


def get_from(entry: Coordinate, known_coords):
    from_name = entry.from_coord[0]
    from_coords = entry.from_coord[1]
    from1, from2 = from_coords[0], from_coords[1]
    from_obj = get_coord_obj(from_name)

    if is_known(from_name, known_coords):
        entry.x = from1 + from_obj.x
        entry.y = from2 + from_obj.y
        known_coords.append(entry)
        return entry
    else:
        return find_coord(from_obj, known_coords)


def clean_from(from1: str, from2: str):
    if from1.startswith('+'):
        from1 = int(from1[1:])
    elif from1.startswith('-'):
        from1 = int(from1[1:])*-1

    if from2.startswith('+'):
        from2 = int(from2[1:])
    elif from2.startswith('-'):
        from2 = int(from2[1:])*-1

    return from1, from2


if __name__ == '__main__':
    all_coords = []
    main()
