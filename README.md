# BootSwitch

This repository now includes a minimal CLI and packaging script so you can "wrap it all up" into a standalone executable.

## Build executable

```bash
./build_exe.sh
```

The generated binary is:

- `dist/BootSwitch` (single-file executable)

## Quick usage

```bash
./dist/BootSwitch --version
./dist/BootSwitch
./dist/BootSwitch --output out/status.txt
```
