from sys import stderr, exit, argv
import src.parser as parser


def main() -> None:
    try:
        if len(argv) < 2:
            print("Usage: python3 -m pacman <config_file>"
                  " (e.g., config.json)", file=stderr)
            exit(1)
        json_content = parser.parser_start(argv[1])
        print(f"==>> json_content: {json_content}")
    except Exception as e:
        print(e, file=stderr)
        exit(1)


if __name__ == "__main__":
    main()
