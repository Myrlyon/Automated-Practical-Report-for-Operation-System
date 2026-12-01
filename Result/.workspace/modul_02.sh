#!/bin/bash
W="Result/.workspace/data/m02"; mkdir -p "$W"
printf 'pear\napple\napple\nplum\n' > "$W/input.txt"
echo '[pipeline: sort | uniq -c]'; sort "$W/input.txt" | uniq -c
echo '[redirection + append]'; printf 'line one\n' > "$W/output.txt"; printf 'line two\n' >> "$W/output.txt"; cat "$W/output.txt"
echo '[filter counts]'; wc -lwc "$W/output.txt"
echo '[stderr redirection]'; ls "$W/missing" 2> "$W/stderr.txt"; printf 'captured: '; test -s "$W/stderr.txt" && echo yes || echo no
