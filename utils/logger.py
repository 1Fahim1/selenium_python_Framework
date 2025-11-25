# tests/common/logger.py

import logging
import sys
import os
from datetime import datetime
from colorlog import ColoredFormatter
"""
Log Utility

Usage:
    from tests.common.logger import get_logger
    log = get_logger(__name__)

    This sets up a logger that prints colorized logs to the console and writes detailed logs to a timestamped file under `/logs`.

Optional:
    You don’t need to pass anything extra unless you want to customize the log directory:
        log = get_logger(__name__, log_dir="my_custom_logs")
"""

def get_logger(name: str = __name__, log_dir: str = "logs") -> logging.Logger:
    log = logging.getLogger(name)

    if not log.handlers:
        log.setLevel(logging.DEBUG)

        # Colored console formatter
        color_formatter = ColoredFormatter(
            fmt='%(log_color)s[%(asctime)s] [%(levelname)s] [%(name)s]: %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S',
            log_colors={
                'DEBUG': 'cyan',
                'INFO': 'green',
                'WARNING': 'yellow',
                'ERROR': 'red',
                'CRITICAL': 'bold_red',
            }
        )

        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.DEBUG)
        console_handler.setFormatter(color_formatter)
        log.addHandler(console_handler)

        # File formatter
        file_formatter = logging.Formatter(
            '[%(asctime)s] [%(levelname)s] [%(name)s]: %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        os.makedirs(log_dir, exist_ok=True)
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        file_path = os.path.join(log_dir, f"test_run_{timestamp}.log")

        file_handler = logging.FileHandler(file_path, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(file_formatter)
        log.addHandler(file_handler)

        log.propagate = False

    return log
