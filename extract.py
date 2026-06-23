# Extract en.lproj/ProPresenter.strings

"""
Usage: python extract.py < en.lproj/ProPresenter.strings > output.tsv

ProPresenter.strings:
/* Comment */ /* Extra Comment */
"KEY" = "VALUE";
or
"KEY" = "VALUE";
or
[empty line]

output.tsv:
KEY    VALUE    
KEY    VALUE    Comment /* Extra Comment */
[tab separated]
"""

import sys
import re


def extract():
    pattern = re.compile(
        r'^\s*"(?P<key>.*?)"\s*=\s*"(?P<value>.*?)";')
    pattern_comment = re.compile(
        r'^\s*/\*\s*(?P<comment>.*?)\s*\*/(\s*/\*\s*(?P<extra_comment>.*?)\s*\*/)?\s*$')
    comment = ""
    extra_comment = ""
    for line in sys.stdin:
        if not line.strip():
            print("\t\t")
            continue
        if comment_line := pattern_comment.match(line):
            comment = comment_line.group('comment')
            extra_comment = comment_line.group('extra_comment') or ""
            continue
        match = pattern.match(line)
        if match:
            key = match.group('key')
            value = match.group('value')
            if comment:
                print(
                    f"{key}\t{value}\t{comment +(' /* ' + extra_comment + ' */' if extra_comment else '')}")
                comment = ""
                extra_comment = ""
            else:
                print(f"{key}\t{value}\t")


if __name__ == "__main__":
    extract()
