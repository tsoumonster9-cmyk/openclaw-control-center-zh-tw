#!/usr/bin/env python3
"""Flip pickUiText arguments so Traditional Chinese is the default (language=zh)."""

import re
from pathlib import Path

src = Path(r"C:\Users\user\.openclaw\workspace\openclaw-control-center-new\src")

# Match pickUiText(language, arg1, arg2)
# We want to swap arg1 and arg2
pattern = re.compile(
    r'pickUiText\s*\(\s*language\s*,\s*'
    r'("(?:[^"\\]|\\.)*")'  # arg1 - currently English
    r'\s*,\s*'
    r'("(?:[^"\\]|\\.)*")'  # arg2 - currently Chinese
    r'\s*\)'
)

total = 0
files_updated = []

for f in src.rglob('*.ts'):
    content = f.read_text(encoding='utf-8')
    new_content = content

    def replace_func(m):
        arg1 = m.group(1)  # currently: English text
        arg2 = m.group(2)  # currently: Chinese text (already Traditional)
        # Swap: arg2 becomes first param (zh), arg1 becomes second param (en)
        return f'pickUiText(language, {arg2}, {arg1})'

    new_content = pattern.sub(replace_func, content)

    if new_content != content:
        f.write_text(new_content, encoding='utf-8')
        count = len(pattern.findall(content))
        files_updated.append((str(f.relative_to(src)), count))
        total += count

print(f'Total pickUiText calls flipped: {total}')
print(f'Files updated: {len(files_updated)}')
for fname, cnt in files_updated:
    print(f'  {fname}: {cnt} calls')
