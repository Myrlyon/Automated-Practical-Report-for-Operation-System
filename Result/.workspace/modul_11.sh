#!/bin/bash
W="Result/.workspace/data/m11"; mkdir -p "$W"
echo '[permissions]'; printf 'sample\n' > "$W/file.txt"; chmod 644 "$W/file.txt"; stat -c '%A (%a) %n' "$W/file.txt"
chmod u=rw,go=r "$W/file.txt"; stat -c '%A (%a) %n' "$W/file.txt"
echo '[umask 077]'; (umask 077; touch "$W/private.txt"; umask); stat -c '%A (%a) %n' "$W/private.txt"
