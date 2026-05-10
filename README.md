# lightweight_mem0

This repository contains the lightweight `mem0` package used by `dlchat-server`.

It is maintained as a trimmed, dependency-aware fork so the main server can:

- avoid unnecessary eager imports during startup
- keep the `mem0` package versioned independently from the main repo
- consume the package as a Git submodule at `third_party/mem0`

The package root is the Python import root, so adding the parent directory to `sys.path` keeps imports as `import mem0`.