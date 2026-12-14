"""kiger: compact csv utility for num locale (python)"""
import sys

def run(args: list[str]) -> int:
    print("kiger: num-locale ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
