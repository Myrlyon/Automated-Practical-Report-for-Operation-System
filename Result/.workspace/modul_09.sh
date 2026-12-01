#!/bin/bash
W="Result/.workspace/data/m09"; mkdir -p "$W"
cat > "$W/structures.sh" <<'EOF'
#!/bin/sh
case "$1" in start) echo case=start ;; stop) echo case=stop ;; *) echo case=unknown ;; esac
for n in 1 2 3; do printf 'for:%s ' "$n"; done; echo
i=1; while [ "$i" -le 3 ]; do printf 'while:%s ' "$i"; i=$((i+1)); done; echo
sum() { echo "sum=$(( $1 + $2 ))"; }
sum 4 5
EOF
echo '[case, for, while, function]'; sh "$W/structures.sh" start
