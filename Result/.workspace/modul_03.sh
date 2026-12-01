#!/bin/bash
W="Result/.workspace/data/m03-laprak"; mkdir -p "$W/sub"
rm -f "$W/hard-link.txt" "$W/symbolic-link.txt"
printf 'alpha\nbeta\n' > "$W/sub/source.txt"
cp "$W/sub/source.txt" "$W/copy.txt"; ln "$W/copy.txt" "$W/hard-link.txt"; ln -s copy.txt "$W/symbolic-link.txt"
echo '[working path]'; pwd; echo "$W"
echo '[link metadata]'; ls -li "$W"; stat -c '%F mode=%a links=%h %n' "$W/copy.txt" "$W/hard-link.txt" "$W/symbolic-link.txt"
echo '[find/grep]'; find "$W" -maxdepth 2 -type f -print | sort; grep -n beta "$W/copy.txt"
