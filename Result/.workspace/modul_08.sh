#!/bin/bash
W="Result/.workspace/data/m08"; mkdir -p "$W"
cat > "$W/interactive.sh" <<'EOF'
#!/bin/sh
printf 'Nama: '
read -r nama
printf 'Halo, %s\n' "$nama"
EOF
cat > "$W/args.sh" <<'EOF'
#!/bin/sh
printf 'program=%s arg1=%s count=%s\n' "$0" "$1" "$#"
EOF
cat > "$W/condition.sh" <<'EOF'
#!/bin/sh
if [ "$1" -gt 0 ]; then echo positif; else echo bukan-positif; fi
EOF
echo '[read input]'; printf 'Praktikan\n' | sh "$W/interactive.sh"
echo '[parameters]'; sh "$W/args.sh" sampel kedua
echo '[if condition]'; sh "$W/condition.sh" 7; sh "$W/condition.sh" 0
