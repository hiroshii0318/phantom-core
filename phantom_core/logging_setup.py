import logging
import sys


class KeyValueFormatter(logging.Formatter):
    def format(self, record):
        base = f"level={record.levelname.lower()} msg={record.getMessage()}"
        extras = {
            k: v
            for k, v in record.__dict__.items()
            if k not in logging.LogRecord("", 0, "", 0, "", (), None).__dict__
        }
        if extras:
            pairs = " ".join(f"{k}={v}" for k, v in sorted(extras.items()))
            base = f"{base} {pairs}"
        return base


def configure_logging(level: str = "INFO") -> logging.Logger:
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(KeyValueFormatter())
    logger = logging.getLogger("phantom_core")
    logger.setLevel(level.upper())
    logger.handlers.clear()
    logger.addHandler(handler)
    logger.propagate = False
    return logger
