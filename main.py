"""Compare keyed CSV snapshots and report schema drift."""
import csv
import io


def read_table(text, key=None):
    reader = csv.reader(io.StringIO(text), strict=True)
    try:
        fields = next(reader, [])
        if not fields or len(set(fields)) != len(fields) or not all(fields):
            raise ValueError("Expected unique column names")
        key = key or fields[0]
        if key not in fields:
            raise ValueError(f"Missing key column {key}")
        data = {}
        for values in reader:
            if len(values) != len(fields):
                raise ValueError(f"Wrong width at line {reader.line_num}")
            row = dict(zip(fields, values))
            if not row[key] or row[key] in data:
                raise ValueError(f"Missing or repeated key at line {reader.line_num}")
            data[row[key]] = row
        return fields, data
    except csv.Error as error:
        raise ValueError(str(error)) from error


def analyze(text):
    left, right = text.replace("\r\n", "\n").split("\n---\n")
    old, a = read_table(left)
    new, b = read_table(right, old[0])
    shared = sorted(set(old) & set(new))
    changed = {}
    for key in sorted(a.keys() & b.keys()):
        diff = [field for field in shared if a[key][field] != b[key][field]]
        if diff:
            changed[key] = diff
    return dict(added_columns=sorted(set(new) - set(old)),
                removed_columns=sorted(set(old) - set(new)),
                added=sorted(b.keys() - a.keys()), removed=sorted(a.keys() - b.keys()),
                changed=changed)

    
if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 input")
    args = parser.parse_args()
    try:
        report = analyze(args.file.read_text(encoding="utf-8-sig"))
        print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, OSError, ArithmeticError, KeyError, TypeError) as error:
        parser.error(str(error))
