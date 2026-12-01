import subprocess
import sys
import tempfile
from pathlib import Path


EXERCISES = {
    1: [
        "cal -y | head -5",
        "ls -la /etc | head -5",
        "mkdir -p prak1 && cp /etc/group prak1/tes1 && cp prak1/tes1 prak1/tes2 && cp prak1/tes1 prak1/tes3 && cmp prak1/tes1 prak1/tes2 && cmp prak1/tes1 prak1/tes3 && printf 'Three copies verified\\n' && printf 'y\\n' | rm -i prak1/tes1 && test ! -e prak1/tes1 && echo 'Confirmed removal'",
    ],
    2: [
        "ls -la . > baru && ls -la /etc/passwd >> baru && sort < baru > baru.urut && sort < baru > baru.urut && printf 'Sorted rows: ' && wc -l < baru.urut",
        "mkdir latihan2 2>rmdirerror.txt; mkdir latihan2 2>>rmdirerror.txt; printf 'Captured error: '; test -s rmdirerror.txt && echo yes",
        "sort <<'@@@' > kota.urut\nJakarta\nBandung\nSurabaya\nPadang\nPalembang\nLampung\n@@@\ncat kota.urut",
        "printf 'dog cat\\ncat duck\\ndog chicken\\nchicken duck\\nchicken cat\\ndog duck\\n' > hello.txt && sort hello.txt | uniq && echo 'dog without cat:' && grep 'dog' hello.txt | grep -v 'cat'",
    ],
    3: [
        "mkdir -p tree/A tree/B tree/C tree/A/D && printf 'hello world\\n' > tree/A/sample.txt && ln tree/A/sample.txt tree/A/hard.txt && ln -s sample.txt tree/A/soft.txt && ls -li tree/A",
        "find tree -maxdepth 3 -type f -print | sort && grep -n hello tree/A/sample.txt",
        "cp /etc/passwd tree/passwd.copy && test -s tree/passwd.copy && echo 'passwd copy verified'",
    ],
    5: [
        "ps -eo user,pid,ppid,%cpu,time,comm --sort=-%cpu | head -6",
        "sleep 1 & p=$!; jobs -l; ps -o pid,ppid,stat,ni,comm -p \"$p\"; wait \"$p\"; echo \"sleep exit=$?\"",
    ],
    7: [
        "mkdir -p home-test && printf 'echo profile-loaded\\n' > home-test/.bashrc && HOME=\"$PWD/home-test\" bash --rcfile \"$PWD/home-test/.bashrc\" -ic 'echo interactive-test' 2>&1 | tail -4",
        "printf '#!/bin/sh\\necho script-arg:$1\\n' > hello.sh && chmod +x hello.sh && ./hello.sh practicum",
        "sleep 1 & p=$!; jobs -l; wait \"$p\"; echo 'job completed'",
    ],
    9: [
        "cat > salin.sh <<'EOF'\n#!/bin/sh\n[ \"$#\" -eq 2 ] || { echo 'usage: salin.sh source target' >&2; exit 1; }\n[ -f \"$1\" ] || { echo 'source missing'; exit 1; }\n[ -d \"$2\" ] && { echo 'target is a directory'; exit 1; }\n[ -e \"$2\" ] && { printf 'replace? [y/N] '; read answer; [ \"$answer\" = y ] || exit 1; }\ncp -- \"$1\" \"$2\"\nEOF\nchmod +x salin.sh && printf 'data\\n' > source.txt && ./salin.sh source.txt target.txt && cmp source.txt target.txt && echo 'copy verified'",
        "cat > checkdir.sh <<'EOF'\n#!/bin/sh\n[ \"$#\" -eq 1 ] || exit 1\n[ -d \"$1\" ] && ls -ld -- \"$1\" || echo 'not a directory'\nEOF\nchmod +x checkdir.sh && ./checkdir.sh .",
        "cat > pph.sh <<'EOF'\n#!/bin/sh\nread -r gaji\nif [ \"$gaji\" -le 10000 ]; then pph=$((gaji * 15 / 100)); elif [ \"$gaji\" -le 35000 ]; then pph=$((1500 + (gaji - 10000) * 25 / 100)); else pph=$((7750 + (gaji - 35000) * 35 / 100)); fi\necho \"Pajak Penghasilan = $pph\"\nEOF\nprintf '60000\\n' | sh pph.sh",
        "cat > myprog.sh <<'EOF'\n#!/bin/sh\ncase \"$1\" in start|stop|status|restart|reload) echo \"Ini adalah $1\" ;; *) echo 'Usage: myprog.sh {start|stop|status|restart|reload}' >&2; exit 1 ;; esac\nEOF\nsh myprog.sh start && sh myprog.sh invalid 2>&1 || true",
    ],
    10: [
        "cat > fork-exercise.cpp <<'EOF'\n#include <sys/types.h>\n#include <sys/wait.h>\n#include <unistd.h>\n#include <cstdio>\nint main() { pid_t p=fork(); if (p==0) { execlp(\"ls\",\"ls\",\"-al\",\"/etc\",(char*)nullptr); _exit(127); } int s=0; waitpid(p,&s,0); printf(\"child exit=%d\\\\n\",WEXITSTATUS(s)); }\nEOF\ng++ -Wall -Wextra -o fork-exercise fork-exercise.cpp && ./fork-exercise | head -4",
        "free -h | head -2 && grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo",
    ],
    11: [
        "printf 'permission test\\n' > sample.txt && chmod 444 sample.txt && stat -c '%A (%a)' sample.txt && chmod a=r sample.txt && stat -c '%A (%a)' sample.txt && chmod u=r,g=r,o=r sample.txt && stat -c '%A (%a)' sample.txt",
        "(umask 000; touch world.txt); (umask 022; touch world2.txt); stat -c '%A (%a) %n' world.txt world2.txt",
        "mkdir private-home && chmod 700 private-home && stat -c '%A (%a)' private-home",
    ],
    12: [
        "grep -E '^(Character devices|Block devices):|^[[:space:]]+(8|65|128|259)[[:space:]]' /proc/devices",
        "lsblk -o NAME,TYPE,SIZE,MOUNTPOINTS | head -8 && echo 'No removable-media format or mount performed.'",
    ],
    13: [
        "ps -p 1 -o pid,comm,args && systemctl get-default",
        "systemctl list-dependencies --plain --no-pager graphical.target | head -8",
        "echo 'No runlevel change, reboot, password, or bootloader modification performed.'",
    ],
    14: [
        "id && getent passwd nobody && getent group root",
        "echo 'User/group creation, password changes, and deletion are not run on the host.'",
    ],
    15: [
        "mkdir -p source && printf 'package archive exercise\\n' > source/readme.txt && tar -cf tugas.tar source && tar -tf tugas.tar",
        "gzip -c tugas.tar > tugas.tar.gz && gzip -t tugas.tar.gz && tar -tzf tugas.tar.gz && ls -lh tugas.tar tugas.tar.gz",
    ],
}


def main():
    if len(sys.argv) != 3:
        raise SystemExit("usage: run_laprak_exercises.py MODULE process|result")
    module = int(sys.argv[1])
    mode = sys.argv[2]
    if mode not in {"process", "result"}:
        raise SystemExit("mode must be process or result")
    commands = EXERCISES.get(module)
    if commands is None:
        print(f"Modul {module:02d}: sumber tidak memiliki bagian LATIHAN terpisah.")
        return

    with tempfile.TemporaryDirectory(prefix=f"laprak-m{module:02d}-") as tmp:
        workdir = Path(tmp)
        print(f"Modul {module:02d} - latihan aman di direktori sementara")
        for index, command in enumerate(commands, 1):
            if mode == "process":
                print(f"\n$ {command}")
            else:
                print(f"\n[Hasil latihan {index}]")
            result = subprocess.run(
                command,
                shell=True,
                executable="/bin/bash",
                cwd=workdir,
                text=True,
                capture_output=True,
                timeout=30,
            )
            if result.stdout:
                print(result.stdout, end="")
            if result.stderr:
                print(result.stderr, end="", file=sys.stderr)
            if result.returncode:
                print(f"[exit={result.returncode}]")
    print("Selesai.")


if __name__ == "__main__":
    main()
