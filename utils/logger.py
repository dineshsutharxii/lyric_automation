from pathlib import Path
from datetime import datetime
from loguru import logger
import sys

# Create logs directory if it doesn't exist
log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)

# Log file name with timestamp
log_file = log_dir / f"test_run_{datetime.now():%Y%m%d_%H%M%S}.log"

# Remove default logger
logger.remove()

# Console logging
logger.add(
    sys.stdout,
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level:<8} | {message}"
)

# File logging
logger.add(
    log_file,
    level="DEBUG",
    rotation="10 MB",
    retention="10 days",
    compression="zip",
    enqueue=True,
    format="{time:YYYY-MM-DD HH:mm:ss} | {level:<8} | {file}:{line} | {message}"
)

# Export logger
log = logger