from logging import getLogger as __getLogger, Logger, Formatter, StreamHandler
from .env import SETTINGS


def getLogger(name: str) -> Logger:
	"""

	"""
	formatter = Formatter('%(name)-9s | %(levelname)-8s | %(message)s')
	stream_handler = StreamHandler(formatter)

	logger = __getLogger(name)
	logger.setLevel(SETTINGS.loglevel)
	logger.handlers.clear()
	logger.filters.clear()
	logger.addHandler(stream_handler)

	return logger
