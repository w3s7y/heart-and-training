import sys
import argparse


def parse_args(args):
    """

    Args:
        args:

    Returns:

    """
    parser = argparse.ArgumentParser()
    parser.add_argument('-a', '--age', type=int, required=True, help="Your age in years")
    return parser.parse_args(args)


def main():
    args = parse_args(sys.argv[1:])
