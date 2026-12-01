#!/bin/bash
W="Result/.workspace/data/m07"; mkdir -p "$W"
printf '#!/bin/sh\necho script-arg:$1\n' > "$W/hello.sh"; chmod u+x "$W/hello.sh"
echo '[script execution]'; "$W/hello.sh" practicum
echo '[alias in isolated bash]'; bash --noprofile --norc -c 'shopt -s expand_aliases; alias greet="echo alias-ok"; eval greet'
echo '[job control]'; sleep 2 & job=$!; jobs -l; wait "$job"; echo done
