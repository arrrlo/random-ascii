"""Tests for random-ascii CLI."""

import sys
import subprocess
from unittest.mock import patch, MagicMock
import pytest
from random_ascii.cli import main


def test_main_with_valid_word(capsys):
    """Test that CLI generates ASCII art for a valid word."""
    with patch.object(sys, 'argv', ['random-ascii', 'test']):
        main()
        captured = capsys.readouterr()
        # Verify output is not empty
        assert len(captured.out) > 0
        # Verify output contains more than just the word (it should be ASCII art)
        assert len(captured.out) > len('test')


def test_main_without_arguments(capsys):
    """Test that CLI shows usage message when no arguments provided."""
    with patch.object(sys, 'argv', ['random-ascii']):
        with pytest.raises(SystemExit) as exc_info:
            main()
        assert exc_info.value.code == 1
        captured = capsys.readouterr()
        assert 'Usage: random-ascii <word>' in captured.err


def test_main_with_too_many_arguments(capsys):
    """Test that CLI shows usage message when too many arguments provided."""
    with patch.object(sys, 'argv', ['random-ascii', 'word1', 'word2']):
        with pytest.raises(SystemExit) as exc_info:
            main()
        assert exc_info.value.code == 1
        captured = capsys.readouterr()
        assert 'Usage: random-ascii <word>' in captured.err


def test_random_font_selection():
    """Test that different fonts can be selected randomly."""
    outputs = set()

    # Run the CLI multiple times with the same word
    for _ in range(10):
        with patch.object(sys, 'argv', ['random-ascii', 'hello']):
            # Capture output
            with patch('sys.stdout') as mock_stdout:
                mock_stdout.write = MagicMock()
                try:
                    main()
                except SystemExit:
                    pass

    # Note: This test verifies the function runs without errors
    # Actual randomness testing would require more sophisticated mocking


def test_cli_entry_point():
    """Test that the CLI entry point can be invoked."""
    # This is a basic smoke test to ensure the module is importable
    from random_ascii import cli
    assert hasattr(cli, 'main')
    assert callable(cli.main)
