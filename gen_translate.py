"""
Usage: uv run gen_translate.py < original.tsv > zh-Hant.lproj/ProPresenter.strings

original.tsv:
KEY    VALUE    COMMENT
KEY    VALUE    

zh-Hant.lproj/ProPresenter.strings:
/* Comment */
"KEY" = "VALUE";
"""

import sys


def gen_translate():
    for line in sys.stdin:
        if not line.strip():
            print()
            continue
        parts = line.strip().split("\t")
        key = parts[0]
        value = parts[1]
        comment = parts[2] if len(parts) > 2 else ""
        if comment:
            print(f"/* {comment} */")
        print(f'"{key}" = "{value}";')


if __name__ == "__main__":
    gen_translate()
