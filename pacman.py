from sys import stderr, exit, argv
import src.parser as parser
import src.maze as maze

def load_config(cfg_path: str) -> parser.Config:
    return parser.parser_start(cfg_path)

def load_mazes(config: parser.Config):
    return maze.gen_mazelist(config)


def main() -> None:
    try:
        if len(argv) < 2:
            print("Usage: python3 -m pacman <config_file>"
                  " (e.g., config.json)", file=stderr)
            exit(1)
        config = load_config(argv[1])
        mazes = load_mazes(config)
        player_spawn_pos = maze.get_player_spawn_pos(mazes[4])
        super_pacgums_pos = maze.get_super_pacgums_pos(mazes[4])
        # ghost_spawn_pos = maze.get_ghost_spawn_pos(mazes[3])



    except Exception as e:
        print(e, file=stderr)
        exit(1)


if __name__ == "__main__":
    main()
