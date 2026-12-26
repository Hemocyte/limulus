# Security

Please report a security problem
[in private on GitHub](https://github.com/mschieller/limulus/security/advisories/new), not in an issue.
Include a script or command that shows it. Fixes go into the newest version only.

Limulus reads scripts that may come from anyone. It never runs them, and it should finish for any input
without crashing. These are examples of security problems:

- a script that makes it crash, or use far more time or memory than others of its size
- reading a file that ShellCheck wouldn't read with the same options
- output that lets a script control the terminal in a way that ShellCheck's doesn't

A mistake that Limulus doesn't find in a script isn't one. Please open an issue for that.
