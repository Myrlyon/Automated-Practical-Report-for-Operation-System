#!/bin/bash
W="Result/.workspace/data/m06"; mkdir -p "$W/home"
printf 'export LAPRAK_PROFILE=loaded\n' > "$W/home/.bashrc"
echo '[isolated bash profile + history]'
HOME="$W/home" bash --noprofile --rcfile "$W/home/.bashrc" -ic 'printf "HOME=%s profile=%s\n" "$HOME" "$LAPRAK_PROFILE"; history -s "echo practiced"; history 1' 2>&1 | tail -6
echo '[prompt is scoped to child shell]'; PS1='laprak$ ' bash --noprofile --norc -c 'printf "PS1=%s\n" "$PS1"'
