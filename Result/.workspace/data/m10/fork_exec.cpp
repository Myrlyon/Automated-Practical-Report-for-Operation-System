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
