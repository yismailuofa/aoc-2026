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
    parser.add_argument(
        "--debug", action="store_true", help="Wait for VS Code to attach"
    )

    args = parser.parse_args()

    sol_dir = Path(__file__).parent / "solutions" / args.n
    command = [sys.executable]

    with open(sol_dir / args.input, "r", encoding="utf-8") as f:
        if args.debug:
            address = "127.0.0.1:5678"
            command += ["-m", "debugpy", "--listen", address, "--wait-for-client"]
            print(f"Waiting for VS Code to attach at {address}", file=sys.stderr)

        subprocess.run([*command, "sol.py"], cwd=sol_dir, check=True, stdin=f)


if __name__ == "__main__":
    main()
