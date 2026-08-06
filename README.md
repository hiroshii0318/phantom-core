# phantom-core

A minimal task scheduler for long-running background processes.

Phantom Core lets you register periodic jobs in a lightweight daemon loop,
with clean shutdown handling and structured logging out of the box.

## Features

- Interval-based job scheduling with a single background thread
- Graceful SIGTERM/SIGINT handling
- Structured logging setup for container environments
- Zero runtime dependencies (standard library only)

## Install

```bash
pip install .
```

## Usage

```python
from phantom_core import Scheduler

sched = Scheduler()

@sched.task(interval=30)
def heartbeat():
    print("still alive")

sched.run()
```

Or from the command line:

```bash
phantom-core --interval 60
```

## Development

```bash
pip install -r requirements-dev.txt
ruff check .
pytest
```

## License

[MIT](LICENSE)
