import logging
import sys
from pathlib import Path
from logging.handlers import RotatingFileHandler


class LoggerManager:
    _instances = {}

    @classmethod
    def get_logger(cls, name: str, log_dir: Path = Path("data/logs"),
                   level: str = "INFO", max_bytes: int = 10_485_760,
                   backup_count: int = 5) -> logging.Logger:
        if name in cls._instances:
            return cls._instances[name]

        log_dir.mkdir(parents=True, exist_ok=True)
        logger = logging.getLogger(name)
        logger.setLevel(getattr(logging, level.upper(), logging.INFO))

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        file_handler = RotatingFileHandler(
            log_dir / f"{name}.log",
            maxBytes=max_bytes,
            backupCount=backup_count,
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        cls._instances[name] = logger
        return logger
