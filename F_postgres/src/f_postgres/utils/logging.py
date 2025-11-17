"""
Logging configuration for the application
"""
import logging
import os
import sys
from datetime import datetime
from logging.handlers import RotatingFileHandler
from pathlib import Path

def setup_logging(log_level: str = None, log_file: str = None) -> None:
    """
    Configure logging for the application

    Args:
        log_level: The logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: The path to the log file
    """
    # Get log level from environment or use default
    level = getattr(logging, (log_level or os.getenv('LOG_LEVEL', 'INFO')).upper())
    
    # Create logs directory if it doesn't exist
    log_dir = Path('logs')
    log_dir.mkdir(exist_ok=True)
    
    # Set up log file path
    if not log_file:
        log_file = os.getenv('LOG_FILE', 'app.log')
    log_path = log_dir / log_file

    # Configure logging format
    log_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # Set up file handler with rotation
    file_handler = RotatingFileHandler(
        log_path,
        maxBytes=10485760,  # 10MB
        backupCount=5
    )
    file_handler.setFormatter(log_format)

    # Set up console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(log_format)

    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(level)
    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)

    # Log initial message
    root_logger.info(f"Logging initialized at {datetime.now().isoformat()}")
    root_logger.info(f"Log level set to {logging.getLevelName(level)}")
    root_logger.info(f"Log file: {log_path}")

def get_logger(name: str) -> logging.Logger:
    """
    Get a logger instance with the given name

    Args:
        name: The name of the logger

    Returns:
        logging.Logger: The logger instance
    """
    return logging.getLogger(name)