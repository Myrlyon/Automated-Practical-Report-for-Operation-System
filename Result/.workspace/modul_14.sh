#!/bin/bash
W="Result/.workspace/data/m14"; mkdir -p "$W"
echo '[/etc/passwd fields: user uid home shell]'; awk -F: 'NR<=5 {printf "%s %s %s %s\n",$1,$3,$6,$7}' /etc/passwd
echo '[/etc/group fields: group gid members]'; awk -F: 'NR<=5 {printf "%s %s %s\n",$1,$3,$4}' /etc/group
echo '[current account]'; id
echo '[safety]'; echo 'No host user, group, password, or home-directory changes attempted.'
