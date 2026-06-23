# Extract en.lproj/ProPresenter.strings

"""
Usage: python extract.py < en.lproj/ProPresenter.strings > output.tsv

ProPresenter.strings:
/* Content */ /* Extra Content */
"KEY" = "VALUE";
or
"KEY" = "VALUE";
or
[empty line]

output.tsv:
KEY    VALUE    
KEY    VALUE    CONTENT /* Extra Content */
[tab separated]
"""

import sys
import re


def extract():
    pattern = re.compile(
        r'^\s*"(?P<key>.*?)"\s*=\s*"(?P<value>.*?)";')
    pattern_content = re.compile(
        r'^\s*/\*\s*(?P<content>.*?)\s*\*/(\s*/\*\s*(?P<extra_content>.*?)\s*\*/)?\s*$')
    content = ""
    extra_content = ""
    for line in sys.stdin:
        if not line.strip():
            print("\t\t")
            continue
        if content_line := pattern_content.match(line):
            content = content_line.group('content')
            extra_content = content_line.group('extra_content') or ""
            continue
        match = pattern.match(line)
        if match:
            key = match.group('key')
            value = match.group('value')
            if content:
                print(
                    f"{key}\t{value}\t{content +(' /* ' + extra_content + ' */' if extra_content else '')}")
                content = ""
                extra_content = ""
            else:
                print(f"{key}\t{value}\t")


if __name__ == "__main__":
    extract()
