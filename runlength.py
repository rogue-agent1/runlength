#!/usr/bin/env python3
"""Run-length encoding/decoding."""
import sys, re
def encode(s):
    return ''.join(f"{len(list(g))}{c}" if len(list(g))>1 else c 
                   for c, g in [(c, [x for x in grp]) for c, grp in __import__('itertools').groupby(s)])
def decode(s):
    return re.sub(r'(\d+)(.)', lambda m: m.group(2)*int(m.group(1)), s)
if len(sys.argv) < 2: sys.exit("Usage: runlength <encode|decode> [text]")
text = ' '.join(sys.argv[2:]) if len(sys.argv)>2 else sys.stdin.read().rstrip()
print(encode(text) if sys.argv[1]=='encode' else decode(text))
