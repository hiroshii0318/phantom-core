# Contributing

Thanks for considering a contribution!

## Setup

```bash
git clone https://github.com/hiroshii0318/phantom-core.git
cd phantom-core
make install
```

## Guidelines

- Run `make lint` and `make test` before opening a PR.
- Keep the line length at 100 characters (ruff config).
- New features need test coverage and a CHANGELOG entry.
- Avoid adding runtime dependencies; phantom-core is stdlib-only by design.

## Reporting issues

Include your Python version, OS, and a minimal reproduction snippet.
