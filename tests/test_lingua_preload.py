"""Tests for the preload_lingua utility."""
from unittest.mock import patch, MagicMock

from leanctx.compressors import preload_lingua


def test_preload_lingua_calls_compress():
    """preload_lingua creates a Lingua instance and calls compress."""
    with patch("leanctx.compressors.lingua.Lingua") as MockLingua:
        instance = MockLingua.return_value
        instance.compress.return_value = ([], MagicMock())
        preload_lingua()
        MockLingua.assert_called_once()
        instance.compress.assert_called_once_with([{"role": "user", "content": "."}])
