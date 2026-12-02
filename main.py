import argparse
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("n", help="Solution number")
    parser.add_argument(
        "input", nargs="?", default="in", help="Input file in the solution directory"
    )

    args = parser.parse_args()

    sol_dir = Path(__file__).parent / "solutions" / args.n

    with open(sol_dir / args.input, "r", encoding="utf-8") as f:
        subprocess.run(
            [sys.executable, "solution.py"], cwd=sol_dir, check=True, stdin=f
        )


if __name__ == "__main__":
    main()
