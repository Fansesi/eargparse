import argparse


def _create_parser():
    """Creates main parser."""
    # TODO(burak): change this to eargparse.ArgumentParser
    parser = argparse.ArgumentParser(
        prog="eargparse",
        description="Enhanced argparse experience",
    )

    subparsers = parser.add_subparsers()

    # "config" command
    parser_config = subparsers.add_parser(
        "config", help="Modifies configuration"
    )
    parser_config.add_argument(
        "-g",
        "--global",
        action="store_true",
        help="Edit global configurations",
    )
    parser_config.add_argument(
        "-l",
        "--local",
        action="store_true",
        help="Edit local configurations",
    )

    # "check" command
    parser_config = subparsers.add_parser("check", help="Check for path usage")
    parser_config.add_argument("dir", default=".", help="Directory to search.")

    return parser


def main():
    parser = _create_parser()
    args = parser.parse_args()
    print(vars(args))
