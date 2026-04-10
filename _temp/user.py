def main(argv):
    if len(argv) == 1:
        filename = input("Enter filename: ")
    elif len(argv) == 2:
        filename = argv[1]
    else:
        raise SystemExit(f"Usage: {argv[0]} [filename]")