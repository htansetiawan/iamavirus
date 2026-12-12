#!/bin/bash
# Pass the extracted v42 directory, followed by the local study JSONL.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
bot="$(cd "$1" && pwd)"
scratch="$(mktemp -d)"
sources=()
for file in "$bot"/src/*.c; do
    if [[ "$file" != */*main.c ]]; then sources+=("$file"); fi
done
gcc -std=c11 -D_POSIX_C_SOURCE=199309L -pthread -I"$bot/src" -fsanitize=undefined -fno-sanitize-recover=all \
    "$here/test_opening.c" "${sources[@]}" -lm -o "$scratch/test_opening"
"$scratch/test_opening"
python3 "$here/check.py" "$bot" "$2"
