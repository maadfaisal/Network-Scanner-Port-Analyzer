import logging
import sys
from logging.handlers import RotatingFileHandler
from src.config import LOGS_DIR

# Define log file path
LOG_FILE = LOGS_DIR / "app.log"

def setup_logger(name: str = "NetScanner") -> logging.Logger:
    """
    Configures and returns a professional logger.
    Logs to both console and a rotating file.
    """
    logger = logging.getLogger(name)
    
    # Avoid duplicate handlers if setup_logger is called multiple times
    if not logger.handlers:
        logger.setLevel(logging.DEBUG)

        # Create formatters
        file_formatter = logging.Formatter(
            fmt='%(asctime)s | %(levelname)-8s | %(module)s:%(lineno)d | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        # We use a simpler formatter for the console so it doesn't clutter the UI
        console_formatter = logging.Formatter(
            fmt='[%(levelname)s] %(message)s'
        )

        # File Handler (Rotating log files, max 5MB, keep 3 backups)
        file_handler = RotatingFileHandler(
            LOG_FILE, maxBytes=5*1024*1024, backupCount=3, encoding='utf-8'
        )
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(file_formatter)

        # Console Handler (Only WARNING and above to avoid cluttering CLI)
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.WARNING)
        console_handler.setFormatter(console_formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger

# Global logger instance
logger = setup_logger()
