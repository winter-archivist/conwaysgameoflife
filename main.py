from time import sleep


class ConwaysGame:
    def __init__(self, map_width: int, map_height: int, initial_population: list, generations: int = 2, generation_time: float = 0.5) -> None:
        self.map_width: int = map_width
        self.map_height: int = map_height
        self.map = self.__generate_map__()
        self.initial_population: list = initial_population
        self.generations: int = generations
        self.generation_time: float = generation_time

    def __generate_map__(self) -> list:
        return [[False for y in range(self.map_height)] for x in range(self.map_width)]

    def __apply_initial_population__(self) -> None:
        for pair in self.initial_population:
            self.map[pair[0]][pair[1]] = True

    def __print_string_map__(self) -> None:
        print('\n')
        string_map: str = ''
        for y in range(self.map_height):
            for x in range(self.map_width):
                if self.map[x][y]:
                    string_map += '◼'
                else:
                    string_map += '◻'
            if y < self.map_height - 1:
                string_map += '\n'
        print(string_map)

    def __living_neighbors__(self, x, y) -> int:
        surrounding_cords: list = \
            [
                [x-1, y-1], [x, y-1], [x+1, y-1],
                [x-1, y],             [x+1, y],
                [x-1, y+1], [x, y+1], [x+1, y+1]
            ]

        living_neighbors: int = 0
        for entry in surrounding_cords:
            if 0 < entry[0] > self.map_width - 1:
                continue
            if 0 < entry[1] > self.map_height - 1:
                continue

            if self.map[entry[0]][entry[1]]:
                living_neighbors += 1

        return living_neighbors

    def __step__(self) -> None:
        sleep(self.generation_time)
        new_map: list = self.__generate_map__()
        for y in range(self.map_height):
            for x in range(self.map_width):
                living_neighbors: int = self.__living_neighbors__(x, y)
                if self.map[x][y]:
                    if living_neighbors < 2:
                        new_map[x][y] = False
                    elif living_neighbors == 2 or living_neighbors == 3:
                        new_map[x][y] = True
                    elif living_neighbors > 3:
                        new_map[x][y] = False
                else:
                    if living_neighbors == 3:
                        new_map[x][y] = True
        self.map = new_map

    def run(self) -> None:
        self.__apply_initial_population__()
        self.__print_string_map__()

        if self.generations == 0:
            while True:
                self.__step__()
                self.__print_string_map__()
        else:
            for generations in range(self.generations):
                self.__step__()
                self.__print_string_map__()


if __name__ == '__main__':
    glider = \
        [
            (2, 1),
            (3, 2),
            (1, 3),
            (2, 3),
            (3, 3)
        ]

    game = ConwaysGame(25, 25, glider, 0, 0.18)
    game.run()
