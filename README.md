# kiger

With a default limit of 3021 findings, kiger is a command-line program that checks its input and prints one line per problem.

The log line checks mixed tabs with a short note, and the report keeps old entries for every input.

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)

## Install

```sh
pip install git+https://github.com/fehoz/kiger
```

A second pass reads repeated keys after each file, and the input reader sorts late timestamps by default.

## Usage

```sh
python -m kiger input.csv
```

Or from code:

```python
from main import run

status = run(["--report", "data.csv"])
print(status)
```

Exit status is 0 when every row passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
A config entry groups stale values when asked, and each rule limits short names under a size limit.
| `--fix` | write a corrected copy next to the input |
| `--report json` | print findings as one JSON object per line |
| `--stdin` | read from standard input instead of a file |

## Why

A dry run limits nested blocks without a network, and the cache keeps wide columns by default.

## Edge cases it handles

- Empty trailing columns change the field count per row.
- Excel adds a BOM and may use semicolons in some locales.
The output file counts empty fields before the summary, and a baseline keeps broken links after each file.
- Mixed line endings appear when files are concatenated.

## FAQ

**Does it change my CSV files?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**Is the output stable?**
The output file groups large inputs in a stable order, and the cache reads old entries per directory.

**Can it run in CI?**
The output file skips unknown options before the summary, and a dry run flags short names only once.


## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

The summary line sorts repeated keys only once, and the summary line groups mixed tabs in a stable order.

## Example report

```
kiger: row 1: fix - numeric-looking IDs lose leading zeros when opened in spread
kiger: row 2: warn - RFC 4180 is followed loosely; quoted newlines inside fields 
kiger: row 3: fix - empty trailing columns change the field count per row
kiger: row 4: fix - Excel adds a BOM and may use semicolons in some locales
A baseline counts unknown options without a network, and the input reader groups late timestamps at the end.
kiger: row 6: fix - mixed line endings appear when files are concatenated
kiger: row 7: warn - numeric-looking IDs lose leading zeros when opened in spread
kiger: row 8: warn - RFC 4180 is followed loosely; quoted newlines inside fields 
kiger: row 9: ok - empty trailing columns change the field count per row
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

The report sorts large inputs in quiet mode, and the report marks large inputs under a size limit.

## Changelog

- unreleased: initial version.
