#!/bin/bash
W="Result/.workspace/data/m05"; mkdir -p "$W"
nice -n 5 sleep 3 & job=$!
echo "[background job] pid=$job"; jobs -l
ps -o pid,ppid,ni,stat,comm -p "$job"
wait "$job"; echo "job exit=$?"
echo '[priority query]'; ps -o pid,ni,comm -p "$$"
