---
name: verify-a-cli
description: Check a command-line tool the way a user would, before opening a pull request. Use for any change to a CLI.
---
# Verify a CLI

1. Build the binary the way the README says.
2. Run `--help` and the help of any changed subcommand; check it reads well
   and matches the README.
3. Run every README example the change touches, and check the output and the
   exit code.
4. Try the failure paths the change adds: bad arguments, missing files, no
   network. They must fail with a clear message and a non-zero exit code.

Paste the commands and their output in the pull request.
