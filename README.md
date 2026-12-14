# kiger

This repository holds kiger, a dependency-free Python helper that makes num locale on CSV files predictable.

kiger: compact csv utility for num locale (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)

## Install

```sh
pip install git+https://github.com/fehoz/kiger
```

No runtime dependencies. Tested with Python 3.10+.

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
| `--strict` | fail on the first problem instead of collecting all of them |
| `--fix` | write a corrected copy next to the input |
| `--report json` | print findings as one JSON object per line |
| `--stdin` | read from standard input instead of a file |

## Why

The tool exists because numeric-looking IDs lose leading zeros when opened in spreadsheets. A related trap is that RFC 4180 is followed loosely; quoted newlines inside fields are common.

## Edge cases it handles

- Empty trailing columns change the field count per row.
- Excel adds a BOM and may use semicolons in some locales.
- Header names often differ only in case, spaces or punctuation.
- Mixed line endings appear when files are concatenated.

## FAQ

**Does it change my CSV files?**
Only with `--fix`, and then it writes a new file; the input is never modified in place.

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.


## Contributing

Please include the exact input that misbehaves; edge cases are the whole point of this tool.

## Background

Numeric-looking IDs lose leading zeros when opened in spreadsheets. RFC 4180 is followed loosely; quoted newlines inside fields are common. Empty trailing columns change the field count per row. Excel adds a BOM and may use semicolons in some locales. Header names often differ only in case, spaces or punctuation. Mixed line endings appear when files are concatenated.

## Example report

```
kiger: row 1: fix - numeric-looking IDs lose leading zeros when opened in spread
kiger: row 2: warn - RFC 4180 is followed loosely; quoted newlines inside fields 
kiger: row 3: fix - empty trailing columns change the field count per row
kiger: row 4: fix - Excel adds a BOM and may use semicolons in some locales
kiger: row 5: warn - header names often differ only in case, spaces or punctuatio
kiger: row 6: fix - mixed line endings appear when files are concatenated
kiger: row 7: warn - numeric-looking IDs lose leading zeros when opened in spread
kiger: row 8: warn - RFC 4180 is followed loosely; quoted newlines inside fields 
kiger: row 9: ok - empty trailing columns change the field count per row
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity. There is no configuration file, only flags.

## Changelog

- unreleased: initial version.
