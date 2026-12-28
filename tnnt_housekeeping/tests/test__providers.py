"""
Unit tests for the providers in tnnt_housekeeping.providers.
"""

# Standard Library
import logging
from unittest.mock import Mock

# Alliance Auth
from allianceauth.utils.testing import NoSocketsTestCase

# TN-NT Auth Housekeeping
from tnnt_housekeeping import __title__
from tnnt_housekeeping.providers import AppLogger


class TestAppLogger(NoSocketsTestCase):
    """
    Unit tests for the AppLogger class in tnnt_housekeeping.providers.
    """

    def test_adds_prefix_to_log_message(self):
        """
        Test that the AppLogger correctly adds the prefix to log messages.

        :return:
        :rtype:
        """

        mock_logger = Mock(spec=logging.Logger)

        logger = AppLogger(mock_logger)
        logger.info("Test message")

        mock_logger.log.assert_called_once_with(
            logging.INFO, f"[{__title__}] Test message"
        )

    def test_handles_empty_message(self):
        """
        Test that the AppLogger correctly handles an empty log message.

        :return:
        :rtype:
        """
        mock_logger = Mock(spec=logging.Logger)

        logger = AppLogger(mock_logger)
        logger.info("")

        mock_logger.log.assert_called_once_with(logging.INFO, f"[{__title__}] ")

    def test_handles_kwargs_in_log_message(self):
        """
        Test that the AppLogger correctly handles additional keyword arguments in log messages.

        :return:
        :rtype:
        """

        mock_logger = Mock(spec=logging.Logger)

        logger = AppLogger(mock_logger)
        logger.info("Test message", extra={"key": "value"})

        mock_logger.log.assert_called_once_with(
            logging.INFO, f"[{__title__}] Test message", extra={"key": "value"}
        )
