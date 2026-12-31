from sys import stderr, exit, argv
import src.parser as parser
import src.mazefile as mazegen
from src.draw.windows import pygamewindows


def load_config(cfg_path: str) -> parser.Config:
    return parser.parser_start(cfg_path)


def load_mazes(config: parser.Config):
    return mazegen.gen_maze(config)


def main() -> None:
    try:
        if len(argv) < 2:
            print(
                "Usage: python3 -m pacman <config_file> (e.g., config.json)",
                file=stderr,
            )
            exit(1)
        config = load_config(argv[1])
        mazes = load_mazes(config)
        win = pygamewindows(800, 800, "PAC MAN", config, mazes)
        win.run()

        # test print mazes
        for x, row in enumerate(mazes[9].maze):
            for y, cell in enumerate(row):
                if cell == 15:
                    print("#", end=" ")
                else:
                    if cell == 0:
                        print(" ", end=" ")
                    else:
                        print("C", end=" ")
            print()
    except Exception as e:
        print(e, file=stderr)
        exit(1)


if __name__ == "__main__":
    main()
