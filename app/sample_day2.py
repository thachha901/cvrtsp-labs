import json
import os
import sys
from pathlib import Path
from typing import Dict, List


def add(a: int, b: int) -> int:
    return a + b


def main():
    root = Path(".")
    print("sum:", add(1, 2))
    return 0


if __name__ == "__main__":
    main()
