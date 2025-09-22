import argparse
import os
import random
import sys


def truncate_file(src_path, dest_path, n_bytes):
    with open(src_path, "rb") as src_file:
        data = src_file.read()
    if n_bytes >= len(data):
        raise ValueError(
            "n_bytes is greater than the file size, this would produce empty file"
        )
    new_data = data[:n_bytes]
    with open(dest_path, "wb") as dest_file:
        dest_file.write(new_data)
    print(f"Truncated to first {n_bytes} bytes -> {dest_path}")


def flip_bytes(src_path, dest_path, n_changes, seed=None):
    if seed is not None:
        random.seed(seed)
    with open(src_path, "rb") as src_file:
        data = bytearray(src_file.read())
    if n_changes <= 0:
        raise ValueError("n_changes must be greater than 0")
    size = len(data)
    for i in range(n_changes):
        pos = random.randrange(size)
        original_byte = data[pos]

        new_byte = random.randrange(256)
        while new_byte == original_byte:
            new_byte = random.randrange(256)
        data[pos] = new_byte
    with open(dest_path, "wb") as dest_file:
        dest_file.write(data)
    print(f"Flipped {n_changes} random bytes -> {dest_path}")


def insert_random_bytes(src_path, dest_path, n_bytes, seed=None):
    if seed is not None:
        random.seed(seed)
    with open(src_path, "rb") as src_file:
        data = bytearray(src_file.read())
    size = len(data)
    if n_bytes <= 0:
        raise ValueError("n_bytes must be greater than 0")

    positions = sorted(random.randrange(size + 1) for _ in range(n_bytes))
    out = bytearray()
    last = 0
    for pos in positions:
        out.extend(data[last:pos])
        out.append(random.randrange(256))
        last = pos
    out.extend(data[last:])
    with open(dest_path, "wb") as dest_file:
        dest_file.write(out)
    print(f"Inserted {n_bytes} random bytes -> {dest_path}")


def parse_args():
    parser = argparse.ArgumentParser(description="Create a corrupted copy of a PDF")
    parser.add_argument("input", help="Path to the source PDF")
    parser.add_argument("output", help="Path to the corrupted PDF")
    parser.add_argument(
        "--mode",
        choices=["truncate", "flip", "insert"],
        default="truncate",
        help="Type of corruption to perform (default: truncate)",
    )
    parser.add_argument(
        "--n",
        type=int,
        default=1024,
        help="Number of bytes to corrupt (default 1024 for truncate, 10 for flip, 50 for insert)",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional seed for the random number generator",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    if not os.path.isfile(args.input):
        print(f"Error: Input file {args.input} is not a file")
        sys.exit(2)

    if args.n <= 0:
        if args.mode == "truncate":
            args.n = 1024
        elif args.mode == "flip":
            args.n = 10
        elif args.mode == "insert":
            args.n = 50

    if os.path.abspath(args.input) == os.path.abspath(args.output):
        print(
            "Warning: Input and output paths are the same, this will overwrite the input file"
        )

        ans = input("Type 'YES' to proceed and overwrite: ")
        if ans.lower() != "yes":
            print("Aborting...")
            sys.exit(1)

    try:
        if args.mode == "truncate":
            truncate_file(args.input, args.output, args.n)
        elif args.mode == "flip":
            flip_bytes(args.input, args.output, args.n, args.seed)
        elif args.mode == "insert":
            insert_random_bytes(args.input, args.output, args.n, args.seed)
        print(f"Corrupted file saved to {args.output}")
    except Exception as e:
        print("Error:", e, file=sys.stderr)
        sys.exit(3)


if __name__ == "__main__":
    main()
