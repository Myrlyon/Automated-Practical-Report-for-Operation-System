#!/bin/bash
W="Result/.workspace/data/m01"; mkdir -p "$W"
echo "[identity]"; id -u; id -g; id -gn
echo "[date/calendar]"; date '+%F %T %Z'; cal 9 2026 | head -4
echo "[system/files]"; uname -sr; pwd; file /etc/passwd; ls -ld /etc /tmp
echo "[passwd lookup]"; grep '^root:' /etc/passwd | cut -d: -f1,3,6,7
