"""Read-only comparison of exact, nonblank CSV identifier values."""
import argparse
import csv
from itertools import combinations
import json
from pathlib import Path
import sys


def read_keys(path, key):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        header = next(rows, [])
        if not header or any(not name.strip() for name in header):
            raise ValueError("missing or blank column names")
        if len(set(header)) != len(header):
            raise ValueError("duplicate column names")
        if key not in header:
            raise ValueError("key column missing")
        column = header.index(key)
        keys = set()
        count = 0
        for row in rows:
            count += 1
            if len(row) != len(header):
                raise ValueError(f"record {count} has wrong column count")
            value = row[column]
            if not value.strip():
                raise ValueError(f"record {count} has a blank key")
            keys.add(value)
        if not count:
            raise ValueError("split is empty")
    return keys, count


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", required=True, help="Exact column name")
    parser.add_argument("files", nargs="+", type=Path, help="Two or more CSV split files")
    args = parser.parse_args(argv)
    if len(args.files) < 2 or not args.key.strip():
        parser.error("provide a nonblank key and at least two files")
    splits = []
    paths = []
    for index, path in enumerate(args.files, 1):
        try:
            if not path.is_file():
                raise ValueError("expected a readable regular file")
            if any(path.samefile(previous) for previous in paths):
                raise ValueError("split file was already supplied")
            keys, count = read_keys(path, args.key)
        except (OSError, UnicodeError, csv.Error, ValueError) as exc:
            # Decoder and OS messages can contain source fragments or private paths.
            detail = str(exc) if type(exc) is ValueError else {
                "FileNotFoundError": "file not found",
                "PermissionError": "permission denied",
                "UnicodeDecodeError": "invalid UTF-8",
                "Error": "malformed CSV",
            }.get(type(exc).__name__, "could not read file")
            print(f"Split {index}: {detail}", file=sys.stderr)
            return 2
        paths.append(path)
        splits.append((keys, count))
    pairs = [
        {"left": i + 1, "right": j + 1, "shared_keys": len(splits[i][0] & splits[j][0])}
        for i, j in combinations(range(len(splits)), 2)
    ]
    overlap = any(pair["shared_keys"] for pair in pairs)
    print(json.dumps({
        "schema_version": 1,
        "overlap": overlap,
        "splits": [
            {"split": i, "rows": count, "unique_keys": len(keys), "duplicate_rows": count - len(keys)}
            for i, (keys, count) in enumerate(splits, 1)
        ],
        "pairs": pairs,
    }, indent=2))
    return int(overlap)


if __name__ == "__main__":
    raise SystemExit(main())
