#!/bin/bash
W="Result/.workspace/data/m10"; mkdir -p "$W"
cat > "$W/fork_exec.cpp" <<'EOF'
#include <iostream>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>
int main() {
  pid_t pid = fork();
  if (pid < 0) { perror("fork"); return 1; }
  if (pid == 0) { execl("/bin/echo", "echo", "child: exec succeeded", (char*)nullptr); perror("execl"); _exit(127); }
  int status = 0;
  if (waitpid(pid, &status, 0) < 0) { perror("waitpid"); return 1; }
  std::cout << "parent: child=" << pid << " exit=" << WEXITSTATUS(status) << '\n';
}
EOF
echo '[compile + fork/exec/wait]'; g++ -Wall -Wextra -o "$W/fork_exec" "$W/fork_exec.cpp" && "$W/fork_exec"
echo '[memory snapshot]'; free -h | head -2; grep -E '^(MemTotal|MemAvailable|SwapTotal|SwapFree):' /proc/meminfo
