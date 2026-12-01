#!/bin/bash
W="Result/.workspace/data/m13"; mkdir -p "$W"
echo '[init process]'; ps -p 1 -o pid,comm,args
echo '[systemd default target]'; systemctl get-default
echo '[boot summary]'; systemd-analyze time 2>&1 | head -3
echo '[safety]'; echo 'No runlevel change, reboot, root-password, or bootloader modification attempted.'
