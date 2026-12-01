
### Mandatory Terminal Screenshot Tool: Freeze

Use Charmbracelet Freeze for terminal command evidence.

GitHub: https://github.com/charmbracelet/freeze

Before starting:
1. Check whether `freeze` is installed using `command -v freeze`.
2. If unavailable, inform the user and request installation.
3. Never silently skip terminal evidence.

For every important terminal command, use:

```bash
mkdir -p evidence

freeze --execute "COMMAND" \
  --output "evidence/01-command-description.png"
```

Requirements:
- Capture actual command execution and output.
- Use sequential, descriptive filenames.
- Capture important successful and unsuccessful tests.
- Keep screenshots readable.
- Verify that the PNG file exists after generation.
- Never fabricate terminal output.
- Do not use Freeze for GUI application screenshots.

For interactive commands:
- Use an actual terminal screenshot mechanism.
- Do not pretend Freeze captured an interactive session if it cannot.

Freeze is the default tool for terminal evidence.

