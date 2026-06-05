"""Compressor strategies.

A :class:`Compressor` takes a span of chat messages and returns a possibly
smaller span with matching :class:`CompressionStats`. Concrete strategies:

* :class:`Verbatim` — no-op, used when content must not be altered (code,
  errors, tool schemas). The safe default.
* :class:`Lingua` (coming in v0.1) — wraps Microsoft's LLMLingua-2.
* :class:`SelfLLM` (coming in v0.1) — sends the span to the user's own LLM
  with a summarization prompt.

The :class:`Router` (also v0.1) selects a Compressor per content type.
"""

from leanctx.compressors.base import Compressor, ContentType
from leanctx.compressors.lingua import Lingua
from leanctx.compressors.selfllm import SelfLLM
from leanctx.compressors.verbatim import Verbatim


def preload_lingua(
    model: str = "microsoft/llmlingua-2-xlm-roberta-large-meetingbank",
    ratio: float = 0.5,
    device: str | None = None,
) -> None:
    """Preload the LLMLingua-2 model into memory.

    Calling this function on application startup avoids cold-start latency
    on the first Lingua compression request. The model (default ~1.2 GB)
    is loaded into RAM/VRAM and stays resident for the lifetime of the process.

    Args:
        model: Model identifier (default: microsoft/llmlingua-2-xlm-roberta-large-meetingbank).
        ratio: Compression ratio (default: 0.5). Does not affect the loaded model
            but is required to construct the Lingua instance.
        device: Device override (None = auto-detect). See :class:`Lingua`.
    """
    lingua = Lingua(model=model, ratio=ratio, device=device)
    dummy = [{"role": "user", "content": "."}]
    lingua.compress(dummy)


__all__ = ["Compressor", "ContentType", "Lingua", "SelfLLM", "Verbatim", "preload_lingua"]
