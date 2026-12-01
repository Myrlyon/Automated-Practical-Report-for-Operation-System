#!/bin/bash
W="Result/.workspace/data/m04"; mkdir -p "$W"
sleep 4 & child=$!
echo "[process relationship] shell=$$ child=$child"
ps -o pid,ppid,stat,ni,comm -p "$$,$child"
echo '[process tree]'; pstree -p "$$" | head -4
wait "$child"; echo "child exit=$?"
