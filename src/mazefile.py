from mazegenerator import MazeGenerator

def gen_maze(config):

    maze_list = []

    for idx, level in enumerate(config.levels):
        size = (level.width, level.height)
        exit = (level.width - 1, level.height - 1)

        seed = config.seed if idx == 0 else 0

        maze = MazeGenerator(size,
                            perfect = False,
                            entry_cell = (0, 0),
                            exit_cell = exit,
                            seed = seed
                        )
        maze_list.append(maze)

    return maze_list
