#!/bin/bash
W="Result/.workspace/data/m12"; mkdir -p "$W"
echo '[/dev sample]'; ls -l /dev | head -6
echo '[/proc/devices]'; sed -n '1,16p' /proc/devices
echo '[block devices]'; lsblk -o NAME,TYPE,SIZE | head -8
echo '[mount safety]'; findmnt -no TARGET,SOURCE,FSTYPE /; echo 'No removable-media mount/format attempted.'
