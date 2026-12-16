"""Group CSV files with identical ordered headers."""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path


def group_headers(directory):
    groups = defaultdict(list)
    for path in sorted(directory.glob("*.csv")):
        if path.is_symlink() or not path.is_file():
            continue
        with path.open(encoding="utf-8-sig", newline="") as stream:
            fields = next(csv.reader(stream, strict=True), None)
        if fields:
            groups[tuple(fields)].append(path.name)
    return [{"columns": fields, "files": names} for fields, names in groups.items()]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error("Choose an existing directory")
    try:
        print(json.dumps(group_headers(args.directory), indent=2))
    except (OSError, UnicodeError, csv.Error) as error:
        parser.error(str(error))
