"""Hello World CLI."""

import argparse


def greet(name: str = "World") -> str:
    """Return a greeting for the given name."""
    if name == "":
        return "Please try again with a name."
    else:
        return f"Hello, {name}!"


def main() -> None:
    """Print a greeting to stdout."""
    parser = argparse.ArgumentParser(description="Print a Hello World greeting.")
    parser.add_argument(
        "--name",
        default="World",
        help="Name to greet (default: World)",
    )
    args = parser.parse_args()
    print(greet(args.name))


if __name__ == "__main__":
    main()
