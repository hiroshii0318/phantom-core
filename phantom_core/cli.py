import argparse

from phantom_core.core import Scheduler, parse_interval


def main(argv=None):
    parser = argparse.ArgumentParser(prog="phantom-core", description=__doc__)
    parser.add_argument("--interval", default="30s", help="default tick interval (e.g. 30s, 5m)")
    parser.add_argument("--log-level", default="INFO", choices=["DEBUG", "INFO", "WARNING"])
    args = parser.parse_args(argv)

    scheduler = Scheduler(log_level=args.log_level)

    @scheduler.task(interval=parse_interval(args.interval))
    def tick():
        print("tick")

    scheduler.run()


if __name__ == "__main__":
    main()
