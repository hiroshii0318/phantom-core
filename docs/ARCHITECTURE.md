# Architecture

Phantom Core is intentionally small: one scheduler loop, no external
dependencies.

## Modules

- `phantom_core.core` - the `Scheduler` class and task dataclasses.
  A single background wait-loop dispatches registered callables when their
  interval elapses. POSIX signals stop the loop gracefully.
- `phantom_core.cli` - argument parsing and the default entry point.
- `phantom_core.logging_setup` - key/value log formatter suitable for
  container log collectors.

## Design notes

Tasks run sequentially on the scheduler thread. This is deliberate:
long-running background jobs in this project are I/O bound and rarely
benefit from parallel execution. If you need concurrency, spawn threads
or processes inside your task callable.
