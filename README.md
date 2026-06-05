# leanctx-exploration-20260604

This repo is a learning experiment by Steven Li based on [jia-gao/leanctx](https://github.com/jia-gao/leanctx).

It is not affiliated with the original project. It records one day's experiment with the codebase.

## What's different from upstream

1. Added a `preload_lingua` function in `leanctx/compressors/__init__.py`. It creates a Lingua instance and calls its `compress` method with a dummy one-message input. This forces the model to load into memory.
2. Re-exported `preload_lingua` from the top-level `leanctx/__init__.py` so users can call `leanctx.preload_lingua()`.
3. Added a unit test `tests/test_lingua_preload.py` that mocks the Lingua class and verifies that `preload_lingua` constructs a Lingua instance and calls `compress`.

Total: 2 files modified, 1 file added. Roughly +25 lines of Python code.

## Status

This repo is not maintained. Issues filed here will not be addressed. If you want the maintained version of the project, use [the upstream repo](https://github.com/jia-gao/leanctx).

If something here is useful, port it upstream yourself or open an issue on the upstream repo with a link to this work.

The original project workflow files are stored in `UPSTREAM_WORKFLOWS_DISABLED/` for reference. They are not active in this snapshot.

## License

The original LICENSE file is preserved verbatim in this repository.

## Upstream attribution

Original project: jia-gao/leanctx
Upstream commit at fork time: a907ca5e18d49e4fef5120690666ec53bb6a994f
