#!/bin/bash
W="Result/.workspace/data/m15"; mkdir -p "$W/source"
printf 'package management lab sample\n' > "$W/source/readme.txt"
echo '[tar archive]'; tar -cf "$W/sample.tar" -C "$W/source" .; tar -tf "$W/sample.tar"
echo '[gzip compression]'; gzip -c "$W/sample.tar" > "$W/sample.tar.gz"; gzip -t "$W/sample.tar.gz" && echo 'gzip integrity: OK'; ls -lh "$W/sample.tar" "$W/sample.tar.gz"
echo '[RPM availability]'; if command -v rpm >/dev/null 2>&1; then rpm --version; else echo 'rpm is not installed on this Arch Linux host'; fi
echo 'No package removal or installation attempted.'
